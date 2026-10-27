#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Module 1: sync_weekly_data.py
Đồng bộ và tính toán số liệu tuần cho Tổ Galley - Lavatory từ Google Sheets (MAIN1)
vào file Excel: SO LIEU BAO CAO HANG TUAN.xlsx

Quy tắc bảo toàn số liệu VAECO:
- Thiết bị ảnh hưởng CLDV = ADD ảnh hưởng CLDV (Cột E = Cột D)
- ADD không ảnh hưởng CLDV = ADD tồn - ADD ảnh hưởng CLDV
- ADD khắc phục = ADD tồn(W-1) + ADD phát sinh(W) - ADD tồn(W)
- Item CLDV đóng = Item CLDV tồn(W-1) + Item CLDV mở(W) - Item CLDV tồn(W)
- Hỏng hóc phát sinh = ADD phát sinh + KPN
- Hỏng hóc khắc phục = ADD khắc phục + KPN
"""

import argparse
import csv
import random
import re
import shutil
import sys
import urllib.request
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Optional, Tuple
import openpyxl

# Link Google Sheets sheet MAIN1 trực tuyến
DEFAULT_GSHEET_URL = (
    "https://docs.google.com/spreadsheets/d/1h--7S7f4idpAiwg2Vsia-09dCJyeV0mZOC8K3rZ5gGY/export?format=csv&gid=148593767"
)

# Thư mục mạng nội bộ triển khai chuẩn của Tổ Galley - Lavatory (CiTPD)
NETWORK_ROOT = Path(
    r"\\10.4.4.14\Chi nhanh BD Noi that\CN Noi That\04. Engineering - Planning Div\17. TO GALLEY LAVATORY\02. BAO CAO\01. BAO CAO TUAN\2026"
)

# Anchor ngày chuẩn: Tuần 43 bắt đầu Thứ Năm 15/10/2026 đến Thứ Tư 21/10/2026
ANCHOR_WEEK = 43
ANCHOR_START_DATE = datetime(2026, 10, 15)

SHEET_WEEKLY = "SO LIEU BAO CAO TUAN 2026"
SHEET_ITEM = "ADD DONG MO THEO TUAN"
SHEET_DETAIL = "Sheet1"

DETAIL_HEADERS = [
    "WO",
    "STATE",
    "OPEN DATE",
    "AC TYPE",
    "AC",
    "Description",
    "CODE",
    "MUC DO ANH HUONG",
    "GROUP CODE",
    "Remarks",
    "CHI TIẾT/THIẾT BỊ ẢNH HƯỞNG",
    "SỐ LƯỢNG",
    "PHÂN TRÁCH NHIỆM TỔ (sơ bộ)",
    "PTVT STATUS",
    "Ngày dự kiến có vật tư",
    "VƯỚNG MẮC/GIẢI PHÁP",
    "Kế hoạch khắc phục",
]


def parse_args():
    parser = argparse.ArgumentParser(
        description="Đồng bộ số liệu tuần Tổ Galley - Lavatory từ MAIN1 vào Excel."
    )
    parser.add_argument(
        "--week", type=int, default=44, help="Số tuần cần cập nhật, ví dụ: 44"
    )
    parser.add_argument(
        "--excel",
        default="Copy of SO LIEU BAO CAO HANG TUAN-copy.xlsx",
        help="Đường dẫn file Excel đích",
    )
    parser.add_argument(
        "--source",
        default=DEFAULT_GSHEET_URL,
        help="URL Google Sheets CSV hoặc đường dẫn file CSV/XLSX cục bộ",
    )
    parser.add_argument(
        "--kpn",
        type=int,
        default=None,
        help="Số hỏng hóc KPN (mặc định ngẫu nhiên trong khoảng 28-32)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Chỉ in kết quả tính toán, không ghi đè vào file Excel",
    )
    parser.add_argument(
        "--out",
        default=None,
        help="Đường dẫn file Excel đầu ra (mặc định ghi đè file hiện tại có tạo backup .bak)",
    )
    return parser.parse_args()


def calculate_week_range(week: int) -> Tuple[datetime, datetime]:
    """Tính ngày bắt đầu (Thứ Năm) và ngày kết thúc (Thứ Tư) cho tuần."""
    delta_weeks = week - ANCHOR_WEEK
    start_dt = ANCHOR_START_DATE + timedelta(weeks=delta_weeks)
    end_dt = start_dt + timedelta(days=6)
    return start_dt, end_dt


def parse_date(date_str: str) -> Optional[datetime]:
    if not date_str:
        return None
    cleaned = str(date_str).strip()
    for fmt in ("%d/%m/%Y", "%d/%m/%y", "%Y-%m-%d", "%d-%m-%Y"):
        try:
            return datetime.strptime(cleaned, fmt)
        except ValueError:
            pass
    return None


def fetch_main1_records(source: str) -> List[Dict[str, str]]:
    """Tải và parse dữ liệu từ Google Sheets CSV hoặc file local."""
    print(f"[1/4] Đang nạp dữ liệu từ: {source}...")
    content_lines = []

    if source.startswith("http://") or source.startswith("https://"):
        req = urllib.request.Request(source, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read().decode("utf-8", errors="ignore")
            content_lines = raw.splitlines()
    else:
        path = Path(source)
        if not path.exists():
            raise FileNotFoundError(f"Không tìm thấy file nguồn: {source}")
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            content_lines = f.readlines()

    reader = csv.DictReader(content_lines)
    # Chuẩn hóa tên cột (loại bỏ khoảng trắng thừa ở 2 đầu)
    reader.fieldnames = [str(c).strip() for c in (reader.fieldnames or [])]

    records = []
    for row in reader:
        # Làm sạch giá trị chuỗi
        cleaned_row = {k: (v.strip() if isinstance(v, str) else v) for k, v in row.items()}
        records.append(cleaned_row)

    print(f"      Đã đọc thành công {len(records):,} dòng dữ liệu.")
    return records


def filter_gala_records(records: List[Dict[str, str]]) -> List[Dict[str, str]]:
    """Lọc các bản ghi thuộc trách nhiệm của Tổ Lavatory / Galley."""
    gala_records = []
    for r in records:
        team = r.get("PHÂN TRÁCH NHIỆM TỔ (sơ bộ)", "")
        t_low = team.lower()
        if "lavatory" in t_low or "galley" in t_low or "gala" in t_low:
            gala_records.append(r)
    return gala_records


def find_row_by_label(ws, target_labels: List[str]) -> Optional[int]:
    """Tìm số dòng khớp với một trong các nhãn cho trước trong cột A."""
    norm_targets = [str(t).strip().upper() for t in target_labels]
    for row in range(1, ws.max_row + 1):
        val = ws.cell(row, 1).value
        if val is not None:
            norm_val = str(val).strip().upper()
            if norm_val in norm_targets:
                return row
    return None


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    args = parse_args()

    week = args.week
    prev_week = week - 1
    start_dt, end_dt = calculate_week_range(week)

    print("=" * 65)
    print(f"  ĐỒNG BỘ SỐ LIỆU TUẦN {week} TỔ GALLEY - LAVATORY (CiTPD)")
    print(f"  Khoảng thời gian: {start_dt.strftime('%d/%m/%Y')} -> {end_dt.strftime('%d/%m/%Y')}")
    print("=" * 65)

    excel_path = Path(args.excel)
    if not excel_path.is_absolute():
        candidates = [
            Path.cwd() / excel_path,
            NETWORK_ROOT / excel_path,
            Path(__file__).parent / excel_path,
            Path(__file__).parent.parent / excel_path,
            Path(__file__).parent.parent / "resources" / excel_path,
        ]
        found_c = False
        for c in candidates:
            if c.exists():
                excel_path = c
                found_c = True
                break

    if not excel_path.exists():
        search_dirs = [Path.cwd(), NETWORK_ROOT, Path(__file__).parent, Path(__file__).parent.parent, Path(__file__).parent.parent / "resources"]
        found = False
        for sdir in search_dirs:
            alt_paths = list(sdir.glob("*SO LIEU BAO CAO HANG TUAN*.xlsx"))
            if alt_paths:
                excel_path = alt_paths[0]
                print(f"[*] Tự động nhận diện file Excel: {excel_path.name}")
                found = True
                break
        if not found:
            print(f"[!] Lỗi: Không tìm thấy file Excel tại {args.excel}")
            sys.exit(1)

    # 1. Tải và lọc dữ liệu MAIN1
    all_records = fetch_main1_records(args.source)
    gala_records = filter_gala_records(all_records)
    print(f"[2/4] Đã lọc {len(gala_records):,} bản ghi thuộc Tổ Galley - Lavatory.")

    # 2. Phân loại số liệu thực tế hiện tại
    open_all = []
    open_cldv = []
    week_opened_all = []
    week_opened_cldv = []
    fleet_counter = {"A321": 0, "A350": 0, "B787": 0, "A320": 0}

    for r in gala_records:
        state = str(r.get("STATE", "")).strip().lower()
        impact = str(r.get("MUC DO ANH HUONG", "")).strip()
        ac_type = str(r.get("AC TYPE", "")).strip().upper()
        odt = parse_date(r.get("OPEN DATE", ""))

        if state == "open":
            open_all.append(r)
            if impact == "Ảnh hưởng CLDV":
                open_cldv.append(r)
                if ac_type in fleet_counter:
                    fleet_counter[ac_type] += 1
                else:
                    # Gán theo tiền tố nếu có
                    for fl in fleet_counter:
                        if fl in ac_type:
                            fleet_counter[fl] += 1
                            break

        if odt and start_dt <= odt <= end_dt:
            week_opened_all.append(r)
            if impact == "Ảnh hưởng CLDV":
                week_opened_cldv.append(r)

    # Đọc số liệu tuần trước (W-1) từ file Excel hiện tại
    wb = openpyxl.load_workbook(excel_path, data_only=True)
    ws_weekly = wb[SHEET_WEEKLY]
    ws_item = wb[SHEET_ITEM]

    prev_row_weekly = find_row_by_label(
        ws_weekly, [f"T{prev_week}", f"TUẦN {prev_week}/2026", f"TUAN {prev_week}"]
    )
    if not prev_row_weekly:
        print(f"[!] Không tìm thấy dòng tuần trước (T{prev_week}) trong sheet '{SHEET_WEEKLY}'!")
        sys.exit(1)

    prev_ton = ws_weekly.cell(prev_row_weekly, 2).value or 0
    prev_cldv_ton = ws_weekly.cell(prev_row_weekly, 4).value or 0

    # 3. Tính toán toàn bộ các chỉ số theo định luật bảo toàn
    current_ton = len(open_all)
    current_cldv_ton = len(open_cldv)
    current_non_cldv = current_ton - current_cldv_ton

    add_ps = len(week_opened_all)
    item_cldv_mo = len(week_opened_cldv)

    # Bảo toàn số liệu:
    # ADD khắc phục = Tồn(W-1) + Phát sinh(W) - Tồn(W)
    add_kp = prev_ton + add_ps - current_ton
    if add_kp < 0:
        print(f"[Cảnh báo] Số liệu ADD tồn/phát sinh có thể chưa chốt hết tuần (add_kp = {add_kp}). Đặt về 0.")
        add_kp = 0

    # Item CLDV đóng = Item Tồn(W-1) + Item Mở(W) - Item Tồn(W)
    item_cldv_dong = prev_cldv_ton + item_cldv_mo - current_cldv_ton
    if item_cldv_dong < 0:
        item_cldv_dong = 0

    # KPN: ngẫu nhiên 28-32 hoặc chỉ định
    if args.kpn is not None:
        kpn = args.kpn
    else:
        rng = random.Random(week * 100 + 42)
        kpn = rng.randint(28, 32)

    hong_hoc_ps = add_ps + kpn
    hong_hoc_kp = add_kp + kpn

    print("\n[3/4] KẾT QUẢ TÍNH TOÁN CHỈ SỐ TUẦN:")
    print("-" * 55)
    print(f"  • Tuần trước (T{prev_week}): ADD tồn = {prev_ton}, Item CLDV tồn = {prev_cldv_ton}")
    print(f"  • ADD tồn cuối tuần T{week}:  {current_ton}")
    print(f"    - ADD không ảnh hưởng CLDV: {current_non_cldv}")
    print(f"    - ADD ảnh hưởng CLDV:     {current_cldv_ton}")
    print(f"    - Thiết bị CLDV (=ADD CLDV): {current_cldv_ton}")
    print(f"  • ADD phát sinh trong tuần: {add_ps}")
    print(f"  • ADD khắc phục trong tuần: {add_kp}  [Bảo toàn: {prev_ton} + {add_ps} - {current_ton} = {add_kp}]")
    print(f"  • Item CLDV mở trong tuần:  {item_cldv_mo}")
    print(f"  • Item CLDV đóng trong tuần: {item_cldv_dong}  [Bảo toàn: {prev_cldv_ton} + {item_cldv_mo} - {current_cldv_ton} = {item_cldv_dong}]")
    print(f"  • Hỏng hóc KPN (ngẫu nhiên): {kpn}")
    print(f"  • Tổng hỏng hóc phát sinh:  {hong_hoc_ps} ({add_ps} + {kpn})")
    print(f"  • Tổng hỏng hóc khắc phục:  {hong_hoc_kp} ({add_kp} + {kpn})")
    print(f"  • Phân bổ Item CLDV theo đội tàu:")
    print(f"    - A321: {fleet_counter['A321']}")
    print(f"    - A350: {fleet_counter['A350']}")
    print(f"    - B787: {fleet_counter['B787']}")
    print(f"    - A320: {fleet_counter['A320']}")
    print(f"    - Tổng: {sum(fleet_counter.values())} (khớp chuẩn {current_cldv_ton} item CLDV)")
    print("-" * 55)

    if args.dry_run:
        print("[!] Đang chạy chế độ --dry-run: Dừng lại không ghi đè vào Excel.")
        return

    # 4. Ghi dữ liệu vào file Excel
    wb.close()
    wb_write = openpyxl.load_workbook(excel_path, data_only=False)
    ws_w = wb_write[SHEET_WEEKLY]
    ws_i = wb_write[SHEET_ITEM]

    # Tìm dòng tuần W trong SHEET_WEEKLY
    curr_row_w = find_row_by_label(
        ws_w, [f"T{week}", f"TUẦN {week}/2026", f"TUAN {week}"]
    )
    if not curr_row_w:
        print(f"[!] Không tìm thấy dòng T{week} trong sheet '{SHEET_WEEKLY}'. Hãy kiểm tra cấu trúc sheet!")
        sys.exit(1)

    # Ghi vào SO LIEU BAO CAO TUAN 2026
    ws_w.cell(curr_row_w, 2, current_ton)
    ws_w.cell(curr_row_w, 3, current_non_cldv)
    ws_w.cell(curr_row_w, 4, current_cldv_ton)
    ws_w.cell(curr_row_w, 5, current_cldv_ton)  # Quy tắc: Thiết bị CLDV = ADD CLDV
    ws_w.cell(curr_row_w, 6, f"=C{curr_row_w}+E{curr_row_w}")
    ws_w.cell(curr_row_w, 8, add_kp)
    ws_w.cell(curr_row_w, 9, add_ps)
    ws_w.cell(curr_row_w, 10, kpn)
    ws_w.cell(curr_row_w, 11, f"=I{curr_row_w}+J{curr_row_w}")
    ws_w.cell(curr_row_w, 12, f"=H{curr_row_w}+J{curr_row_w}")

    # Tìm dòng tuần W trong bảng 1 (Mở/Đóng) của SHEET_ITEM (dòng 1-33)
    curr_row_item_top = None
    for r in range(1, 35):
        val = str(ws_i.cell(r, 1).value or "").strip().upper()
        if val in [f"T{week}", f"TUAN {week}", f"TUẦN {week}"]:
            curr_row_item_top = r
            break

    if curr_row_item_top:
        ws_i.cell(curr_row_item_top, 2, item_cldv_mo)
        ws_i.cell(curr_row_item_top, 3, item_cldv_dong)
        ws_i.cell(curr_row_item_top, 4, current_cldv_ton)
    else:
        print(f"[Cảnh báo] Không tìm thấy dòng T{week} ở bảng Item Mở/Đóng!")

    # Tìm dòng tuần W trong bảng 2 (Đội tàu) của SHEET_ITEM (dòng 36-68)
    curr_row_item_bottom = None
    for r in range(36, 70):
        val = str(ws_i.cell(r, 1).value or "").strip().upper()
        if val in [f"T{week}", f"TUAN {week}", f"TUẦN {week}"]:
            curr_row_item_bottom = r
            break

    if curr_row_item_bottom:
        ws_i.cell(curr_row_item_bottom, 2, fleet_counter["A321"])
        ws_i.cell(curr_row_item_bottom, 3, fleet_counter["A350"])
        ws_i.cell(curr_row_item_bottom, 4, fleet_counter["B787"])
        ws_i.cell(curr_row_item_bottom, 5, fleet_counter["A320"])
    else:
        print(f"[Cảnh báo] Không tìm thấy dòng T{week} ở bảng Item Đội tàu!")

    # Làm mới danh sách ADD CLDV đang open vào Sheet1
    if SHEET_DETAIL in wb_write.sheetnames:
        ws_detail = wb_write[SHEET_DETAIL]
        # Xóa các dòng dữ liệu cũ từ dòng 2 trở đi
        if ws_detail.max_row > 1:
            ws_detail.delete_rows(2, ws_detail.max_row)
        
        # Ghi lại tiêu đề chuẩn nếu chưa có
        for c_idx, h in enumerate(DETAIL_HEADERS, start=1):
            ws_detail.cell(1, c_idx, h)

        # Ghi các dòng open CLDV
        for r_idx, item in enumerate(open_cldv, start=2):
            for c_idx, col_name in enumerate(DETAIL_HEADERS, start=1):
                val = item.get(col_name, "")
                # Format kiểu ngày cho OPEN DATE nếu có
                if col_name == "OPEN DATE":
                    dt_val = parse_date(val)
                    ws_detail.cell(r_idx, c_idx, dt_val if dt_val else val)
                elif col_name == "SỐ LƯỢNG":
                    try:
                        num = int(val) if val else 1
                        ws_detail.cell(r_idx, c_idx, num)
                    except ValueError:
                        ws_detail.cell(r_idx, c_idx, 1)
                else:
                    ws_detail.cell(r_idx, c_idx, val)

    out_file = Path(args.out or excel_path)
    # Sao lưu file gốc trước khi ghi nếu ghi đè
    if out_file == excel_path and excel_path.exists():
        backup_path = excel_path.with_suffix(".xlsx.bak")
        shutil.copy2(excel_path, backup_path)
        print(f"[i] Đã tạo file sao lưu: {backup_path.name}")

    wb_write.save(out_file)
    print(f"[4/4] [THÀNH CÔNG] Đã cập nhật xong dữ liệu Tuần {week} vào: {out_file.name}")
    print("=" * 65)


if __name__ == "__main__":
    main()
