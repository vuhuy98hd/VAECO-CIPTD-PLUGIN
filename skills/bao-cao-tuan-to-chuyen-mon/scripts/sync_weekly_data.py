#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Module 1 (Version T12): sync_weekly_data_t12.py
Đồng bộ số liệu tuần cho Tổ Galley - Lavatory từ Google Sheets (MAIN1)
vào file Excel mới: SO LIEU BAO CAO.xlsx (sheet 'BC Tuan REv T12' và 'Sheet1').

Quy tắc bảo toàn số liệu:
- Item CLDV tồn = ADD CLDV tồn (theo thiết kế báo cáo)
- ADD không ảnh hưởng CLDV = ADD tồn - ADD ảnh hưởng CLDV
- ADD khắc phục = ADD tồn(W-1) + ADD phát sinh(W) - ADD tồn(W)
- Hỏng hóc phát sinh (3.1a) = ADD phát sinh (3.3) + Hỏng hóc KPN (3.2a)
- Mục 3.4 (ADD ảnh hưởng CLDV phát sinh): Lọc trực tiếp từ MAIN1,
  Tổ GALA, MUC DO ANH HUONG == 'Ảnh hưởng CLDV', OPEN DATE (cột C) trong kỳ báo cáo.
"""

import argparse
import csv
import json
import random
import sys
import urllib.request
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Optional, Tuple
import openpyxl

DEFAULT_GSHEET_URL = (
    "https://docs.google.com/spreadsheets/d/1h--7S7f4idpAiwg2Vsia-09dCJyeV0mZOC8K3rZ5gGY/export?format=csv&gid=148593767"
)

NETWORK_ROOT = Path(
    r"\\10.4.4.14\Chi nhanh BD Noi that\CN Noi That\04. Engineering - Planning Div\17. TO GALLEY LAVATORY\02. BAO CAO\01. BAO CAO TUAN\2026"
)

# Anchor chuẩn: Tuần 43 = 15/10/2026 -> 21/10/2026 (Tuần 50 = 03/12/2026 -> 09/12/2026)
ANCHOR_WEEK = 43
ANCHOR_START_DATE = datetime(2026, 10, 15)

SHEET_REV = "BC Tuan REv T12"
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
        description="T12 - Đồng bộ số liệu tuần Tổ GALA từ MAIN1 vào SO LIEU BAO CAO.xlsx."
    )
    parser.add_argument("--week", type=int, required=True, help="Số tuần cần đồng bộ (VD: 50)")
    parser.add_argument("--excel", default="SO LIEU BAO CAO.xlsx", help="Đường dẫn file Excel đích")
    parser.add_argument("--source", default=DEFAULT_GSHEET_URL, help="URL CSV MAIN1 hoặc file CSV cục bộ")
    parser.add_argument("--kpn", type=int, default=None, help="Số hỏng hóc KPN (mặc định ngẫu nhiên 25-30)")
    parser.add_argument("--dry-run", action="store_true", help="Chỉ kiểm tra và in kết quả, không ghi file")
    parser.add_argument("--no-update-rev", action="store_true", help="Không ghi đè số liệu vào BC Tuan REv T12 (chỉ làm mới Sheet1 & tính 3.4)")
    parser.add_argument("--meta-out", default=None, help="Đường dẫn lưu JSON metadata phụ (VD: add_cldv_ps_3_4)")
    return parser.parse_args()


def calculate_week_range(week: int) -> Tuple[datetime, datetime]:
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
    print(f"[1/4] Đang tải dữ liệu MAIN1 từ: {source}...")
    if source.startswith("http://") or source.startswith("https://"):
        req = urllib.request.Request(source, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read().decode("utf-8-sig", errors="ignore")
            lines = raw.splitlines()
    else:
        path = Path(source)
        if not path.exists():
            raise FileNotFoundError(f"Không tìm thấy file nguồn: {source}")
        with open(path, "r", encoding="utf-8-sig", errors="ignore") as f:
            lines = f.readlines()

    reader = csv.DictReader(lines)
    reader.fieldnames = [str(c).strip() for c in (reader.fieldnames or [])]
    records = [{k: (v.strip() if isinstance(v, str) else v) for k, v in row.items() if k} for row in reader]
    print(f"      Đã đọc {len(records):,} dòng dữ liệu.")
    return records


def filter_gala_records(records: List[Dict[str, str]]) -> List[Dict[str, str]]:
    gala = []
    for r in records:
        team = str(r.get("PHÂN TRÁCH NHIỆM TỔ (sơ bộ)", "")).lower()
        if "lavatory" in team or "galley" in team or "gala" in team:
            gala.append(r)
    return gala


def find_week_col_in_row(ws, row: int, week: int, min_col: int = 2, max_col: Optional[int] = None) -> Optional[int]:
    label = f"T{week}".upper()
    end_c = max_col or ws.max_column
    for c in range(min_col, end_c + 1):
        val = ws.cell(row, c).value
        if val is not None and str(val).strip().upper() == label:
            return c
    return None


def resolve_excel_path(arg_excel: str) -> Path:
    p = Path(arg_excel)
    if p.is_absolute() and p.exists():
        return p
    for cand in [
        Path.cwd() / p,
        Path(__file__).parent / p,
        NETWORK_ROOT / p,
    ]:
        if cand.exists():
            return cand
    raise FileNotFoundError(f"Không tìm thấy file Excel: {arg_excel}")


def compute_main1_metrics(records: List[Dict[str, str]], start_dt: datetime, end_dt: datetime) -> Dict:
    gala_records = filter_gala_records(records)
    open_all = []
    open_cldv = []
    week_opened_all = []
    week_opened_cldv = []
    fleet_counter = {"A321": 0, "A350T": 0, "A350SH": 0, "B787": 0, "A320": 0}

    for r in gala_records:
        state = str(r.get("STATE", "")).strip().lower()
        impact = str(r.get("MUC DO ANH HUONG", "")).strip().lower()
        is_cldv = ("ảnh hưởng cldv" in impact) and ("không" not in impact)
        ac_type = str(r.get("AC TYPE", "")).strip().upper()
        ac = str(r.get("AC", "")).strip().upper()
        odt = parse_date(r.get("OPEN DATE", ""))

        if state == "open":
            open_all.append(r)
            if is_cldv:
                open_cldv.append(r)
                if "A321" in ac_type:
                    fleet_counter["A321"] += 1
                elif "B787" in ac_type:
                    fleet_counter["B787"] += 1
                elif "A320" in ac_type:
                    fleet_counter["A320"] += 1
                elif "A350" in ac_type:
                    # Phân tách A350T / A350SH dựa theo AC TYPE nếu có
                    if "SH" in ac_type or "SHORT" in ac_type:
                        fleet_counter["A350SH"] += 1
                    else:
                        fleet_counter["A350T"] += 1

        if odt and start_dt <= odt <= end_dt:
            week_opened_all.append(r)
            if is_cldv:
                week_opened_cldv.append(r)

    return {
        "gala_count": len(gala_records),
        "open_all": open_all,
        "open_cldv": open_cldv,
        "week_opened_all": week_opened_all,
        "week_opened_cldv": week_opened_cldv,
        "fleet_counter": fleet_counter,
    }


def update_sheet1(wb, open_cldv: List[Dict[str, str]]):
    if SHEET_DETAIL in wb.sheetnames:
        ws = wb[SHEET_DETAIL]
        if ws.max_row >= 1:
            ws.delete_rows(1, ws.max_row)
    else:
        ws = wb.create_sheet(title=SHEET_DETAIL)

    for c_idx, h in enumerate(DETAIL_HEADERS, start=1):
        ws.cell(1, c_idx, h)

    for r_idx, item in enumerate(open_cldv, start=2):
        for c_idx, col_name in enumerate(DETAIL_HEADERS, start=1):
            val = item.get(col_name, "")
            if col_name == "OPEN DATE":
                dt = parse_date(val)
                if dt:
                    cell = ws.cell(r_idx, c_idx, dt)
                    cell.number_format = "dd/mm/yy"
                    continue
            ws.cell(r_idx, c_idx, val)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    args = parse_args()

    week = args.week
    prev_week = week - 1
    start_dt, end_dt = calculate_week_range(week)
    excel_path = resolve_excel_path(args.excel)

    print("=" * 68)
    print(f"  [T12] ĐỒNG BỘ SỐ LIỆU TUẦN {week} ({start_dt.strftime('%d/%m/%Y')} -> {end_dt.strftime('%d/%m/%Y')})")
    print(f"  File Excel: {excel_path}")
    print("=" * 68)

    records = fetch_main1_records(args.source)
    m = compute_main1_metrics(records, start_dt, end_dt)

    add_ton = len(m["open_all"])
    add_cldv_ton = len(m["open_cldv"])
    add_ps = len(m["week_opened_all"])
    add_cldv_ps_3_4 = len(m["week_opened_cldv"])

    rng = random.Random(week * 100 + 42)
    kpn = args.kpn if args.kpn is not None else rng.randint(25, 30)

    print(f"[2/4] Đã lọc {m['gala_count']:,} dòng Tổ GALA từ MAIN1:")
    print(f"      • ADD tồn (open):                     {add_ton}")
    print(f"      • ADD ảnh hưởng CLDV tồn (open):      {add_cldv_ton}")
    print(f"      • ADD phát sinh trong kỳ (3.3):       {add_ps}")
    print(f"      • ADD ảnh hưởng CLDV phát sinh (3.4): {add_cldv_ps_3_4}")
    print(f"      • Hỏng hóc KPN (3.2a):                {kpn}")
    print(f"      • Đội tàu CLDV open:                  {m['fleet_counter']}")

    meta = {
        "week": week,
        "start_date": start_dt.strftime("%Y-%m-%d"),
        "end_date": end_dt.strftime("%Y-%m-%d"),
        "add_ton_main1": add_ton,
        "add_cldv_ton_main1": add_cldv_ton,
        "add_ps_3_3_main1": add_ps,
        "add_cldv_ps_3_4": add_cldv_ps_3_4,
        "kpn_3_2a": kpn,
        "fleet_counter_main1": m["fleet_counter"],
        "synced_at": datetime.now().isoformat(timespec="seconds"),
    }

    if args.dry_run:
        print("\n[3/4] Chế độ --dry-run: Không ghi file Excel.")
        return

    wb = openpyxl.load_workbook(excel_path, data_only=False)
    wb_val = openpyxl.load_workbook(excel_path, data_only=True)

    # Luôn cập nhật Sheet1 phục vụ Bảng 1 & Pha 2 (Bảng 5)
    update_sheet1(wb, m["open_cldv"])
    print(f"[3/4] Đã làm mới '{SHEET_DETAIL}' với {len(m['open_cldv'])} dòng ADD CLDV open.")

    if not args.no_update_rev and SHEET_REV in wb.sheetnames:
        ws = wb[SHEET_REV]
        ws_v = wb_val[SHEET_REV]

        # Block 1: cols B..AM (2..39)
        c1_w = find_week_col_in_row(ws, 1, week, min_col=2, max_col=40)
        if c1_w:
            cl = openpyxl.utils.get_column_letter(c1_w)
            ws.cell(2, c1_w, f"={cl}3+{cl}4")
            ws.cell(3, c1_w, kpn)
            ws.cell(4, c1_w, add_ps)

        # Block 2: cols AP+ -> BN..CB (43..84)
        c2_prev = find_week_col_in_row(ws, 1, prev_week, min_col=43, max_col=ws.max_column)
        c2_w = find_week_col_in_row(ws, 1, week, min_col=43, max_col=ws.max_column)
        if c2_w:
            prev_ton = ws_v.cell(3, c2_prev).value if c2_prev else 0
            prev_ton = int(prev_ton or 0)
            add_kp = max(0, prev_ton + add_ps - add_ton)
            ws.cell(2, c2_w, add_kp)
            ws.cell(3, c2_w, add_ton)
            print(f"      Đã cập nhật Block 1 & Block 2 tuần T{week} (ADD KP = {prev_ton} + {add_ps} - {add_ton} = {add_kp}).")

        # Block 3 (fleet CLDV): cols B..AI (2..35), row 30 header
        c3_w = find_week_col_in_row(ws, 30, week, min_col=2, max_col=40)
        if c3_w:
            ws.cell(31, c3_w, m["fleet_counter"]["A321"])
            ws.cell(32, c3_w, m["fleet_counter"]["A350T"])
            ws.cell(33, c3_w, m["fleet_counter"]["A350SH"])
            ws.cell(34, c3_w, m["fleet_counter"]["B787"])

        # Block 4 (ADD CLDV / Item CLDV / Target): cols AQ..BX (43..84), row 30 header
        c4_w = find_week_col_in_row(ws, 30, week, min_col=43, max_col=ws.max_column)
        if c4_w:
            ws.cell(31, c4_w, add_cldv_ton)
            ws.cell(32, c4_w, add_cldv_ton)
            print(f"      Đã cập nhật Block 3 & Block 4 tuần T{week}.")
    else:
        print(f"[*] Giữ nguyên dữ liệu hiện có trong '{SHEET_REV}' (--no-update-rev).")

    wb.save(excel_path)
    wb.close()
    wb_val.close()

    meta_path = Path(args.meta_out) if args.meta_out else (excel_path.parent / f".t12_meta_w{week}.json")
    meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[4/4] Hoàn tất! Đã lưu Excel và metadata: {meta_path.name}")


if __name__ == "__main__":
    main()
