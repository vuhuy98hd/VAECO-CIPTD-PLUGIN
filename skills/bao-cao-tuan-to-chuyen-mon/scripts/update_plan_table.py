#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Module 3: update_plan_table.py (Pha 2 Báo cáo tuần CiTPD)
Đọc các câu giải pháp có cú pháp trong Bảng 1 (file Word) sau khi kỹ sư rà soát/chỉnh sửa,
đối chiếu với Sheet1 trong file Excel để lấy Description và thông tin WO,
sau đó cập nhật Bảng 5 (Kế hoạch kiểm tra, khắc phục ADD ảnh hưởng CLDV tuần tới)
và đồng bộ 2 chiều (Local <-> Ổ mạng nội bộ CiTPD 10.4.4.14).

Cú pháp nhận diện trong Bảng 1:
  <Tàu> <Mã ADD> [:] <KP / Khắc phục / T/S> [tại] <Trạm> <Ngày>
  - KP / Khắc phục -> RECTIFY ADD
  - T/S -> T/S ADD
  - Cột DEFECT -> lấy trọn vẹn cột Description của Sheet1
"""

import argparse
import copy
import csv
import io
import re
import shutil
import sys
import urllib.request
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple
import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt
import openpyxl

FONT_FAMILY = "Times New Roman"
SIZE_BODY = Pt(12)

DEFAULT_GSHEET_URL = (
    "https://docs.google.com/spreadsheets/d/1h--7S7f4idpAiwg2Vsia-09dCJyeV0mZOC8K3rZ5gGY/export?format=csv&gid=148593767"
)

NETWORK_ROOT = Path(
    r"\\10.4.4.14\Chi nhanh BD Noi that\CN Noi That\04. Engineering - Planning Div\17. TO GALLEY LAVATORY\02. BAO CAO\01. BAO CAO TUAN\2026"
)

REGEX_SYNTAX = re.compile(
    r"([A-Z]\d{3})\s+(C/\s*\d+|[A-Z0-9/]+)[:\s]+(.*?)(KP|Khắc phục|T/?S)\b(.*?)(HAN|SGN)\s+(\d{1,2}/\d{1,2}(?:/\d{2,4})?)",
    re.IGNORECASE,
)


def parse_args():
    parser = argparse.ArgumentParser(
        description="Pha 2: Cập nhật Bảng 5 Kế hoạch tuần tới từ Giải pháp Bảng 1 trên Word."
    )
    parser.add_argument("--week", type=int, default=44, help="Số tuần báo cáo (ví dụ: 44)")
    parser.add_argument("--docx", default=None, help="Đường dẫn file Word báo cáo")
    parser.add_argument("--excel", default=None, help="Đường dẫn file Excel số liệu")
    return parser.parse_args()


def set_cell(cell, text: str, align):
    text = "" if text is None else str(text)
    if not cell.paragraphs:
        cell.add_paragraph()
    p = cell.paragraphs[0]
    p.alignment = align
    if p.runs:
        run = p.runs[0]
        run.text = text
        for r in list(p.runs[1:]):
            r._r.getparent().remove(r._r)
    else:
        run = p.add_run(text)
    run.font.name = FONT_FAMILY
    run.font.size = SIZE_BODY
    run.bold = False
    for p_extra in list(cell.paragraphs[1:]):
        p_extra._p.getparent().remove(p_extra._p)


def find_files(week: int, custom_docx: Optional[str], custom_excel: Optional[str]):
    # 1. Tìm file Word
    word_filename = f"BAO CAO TUAN {week}-2026 TO GALA.docx"
    local_candidates = [
        Path(word_filename),
        Path(__file__).parent / word_filename,
        Path(__file__).parent.parent / word_filename,
    ]
    local_word = None
    for cand in local_candidates:
        if cand.exists():
            local_word = cand
            break
    if not local_word:
        local_word = Path(__file__).parent / word_filename

    network_word = NETWORK_ROOT / f"TUAN {week}" / word_filename

    target_word = None
    if custom_docx:
        target_word = Path(custom_docx)
    elif network_word.exists() and local_word.exists():
        # Lấy file có thời gian sửa đổi mới nhất (đề phòng kỹ sư sửa trên ổ mạng hoặc local)
        if network_word.stat().st_mtime >= local_word.stat().st_mtime:
            target_word = network_word
            shutil.copy2(network_word, local_word)
        else:
            target_word = local_word
    elif network_word.exists():
        target_word = network_word
        shutil.copy2(network_word, local_word)
    elif local_word.exists():
        target_word = local_word
    else:
        raise FileNotFoundError(f"Không tìm thấy file Word báo cáo tuần {week}!")

    # 2. Tìm file Excel
    excel_candidates = [
        Path(custom_excel) if custom_excel else None,
        Path("Copy of SO LIEU BAO CAO HANG TUAN-copy.xlsx"),
        Path(__file__).parent / "Copy of SO LIEU BAO CAO HANG TUAN-copy.xlsx",
        Path(__file__).parent.parent / "Copy of SO LIEU BAO CAO HANG TUAN-copy.xlsx",
        NETWORK_ROOT / "Copy of SO LIEU BAO CAO HANG TUAN-copy.xlsx",
    ]
    target_excel = None
    for cand in excel_candidates:
        if cand and cand.exists():
            target_excel = cand
            break
    if not target_excel:
        raise FileNotFoundError("Không tìm thấy file Excel số liệu!")

    return target_word, local_word, network_word, target_excel


def load_sheet1_items(excel_path: Path) -> List[Dict]:
    wb = openpyxl.load_workbook(excel_path, data_only=True)
    if "Sheet1" not in wb.sheetnames:
        return []
    ws = wb["Sheet1"]
    items = []
    headers = [ws.cell(1, c).value for c in range(1, ws.max_column + 1)]
    for r in range(2, ws.max_row + 1):
        row_dict = {}
        for c, h in enumerate(headers, start=1):
            if h:
                row_dict[str(h).strip()] = ws.cell(r, c).value
        if row_dict.get("WO"):
            items.append(row_dict)
    return items


def load_gsheet_items(url: str = DEFAULT_GSHEET_URL) -> List[Dict]:
    """Tải bổ sung dữ liệu trực tiếp từ Google Sheets MAIN1 phòng trường hợp Excel chưa đồng bộ tuần mới."""
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = resp.read().decode("utf-8-sig")
        reader = csv.DictReader(io.StringIO(data))
        open_items, closed_items = [], []
        for raw_row in reader:
            row = {k.strip(): v for k, v in raw_row.items() if k}
            if not row.get("WO"):
                continue
            state = str(row.get("STATE") or "").strip().lower()
            if state == "open":
                open_items.append(row)
            else:
                closed_items.append(row)
        return open_items + closed_items
    except Exception as e:
        print(f"      [Cảnh báo] Không tải được dữ liệu bổ sung từ MAIN1: {e}")
        return []


def extract_plan_from_table_1(doc: docx.Document, sheet1_items: List[Dict]) -> List[Dict]:
    if len(doc.tables) < 2:
        return []
    t1 = doc.tables[1]
    results = []

    pattern_with_code = re.compile(
        r"([A-Z]\d{3})\s+(C/\s*\d+|[A-Z0-9/]+)[:\s]+.*?(KP|Khắc phục|T/?S)\b.*?(HAN|SGN)\s+(\d{1,2}/\d{1,2}(?:/\d{2,4})?)",
        re.IGNORECASE,
    )
    pattern_no_code = re.compile(
        r"([A-Z]\d{3})[:\s]+.*?(KP|Khắc phục|T/?S)\b.*?(HAN|SGN)\s+(\d{1,2}/\d{1,2}(?:/\d{2,4})?)",
        re.IGNORECASE,
    )

    for r in t1.rows[1:]:
        if len(r.cells) <= 4:
            continue
        dev_context = r.cells[2].text.strip().upper() if len(r.cells) > 2 else ""
        solution_cell_text = r.cells[4].text
        for line in solution_cell_text.split("\n"):
            line_str = line.strip()
            if not line_str:
                continue
            
            m1 = pattern_with_code.search(line_str)
            m2 = pattern_no_code.search(line_str)

            ac_m, code_m, act_m, sta_m, dt_m = None, None, None, None, None
            if m1:
                ac_m, code_m, act_m, sta_m, dt_m = m1.groups()
            elif m2:
                ac_m, act_m, sta_m, dt_m = m2.groups()
            else:
                continue

            matched_it = None
            if code_m:
                code_norm = re.sub(r"\s+", "", code_m.upper())
                code_clean = code_norm.replace("C/", "").lstrip("C").strip()
                if code_clean:
                    for it in sheet1_items:
                        it_ac = str(it.get("AC") or "").strip().upper()
                        it_desc = str(it.get("Description") or "").upper()
                        it_wo = str(it.get("WO") or "").strip().upper()
                        if it_ac == ac_m.upper() and (
                            code_norm in it_desc
                            or code_clean in it_desc
                            or code_norm in it_wo
                            or code_clean == it_wo
                            or code_clean in it_wo
                        ):
                            matched_it = it
                            break

            # Nếu chưa khớp theo mã, đối chiếu theo Tàu và Thiết bị tương ứng trong dòng Table 1
            if not matched_it and dev_context:
                for it in sheet1_items:
                    it_ac = str(it.get("AC") or "").strip().upper()
                    it_dev = str(it.get("CHI TIẾT/THIẾT BỊ ẢNH HƯỞNG") or "").upper()
                    if it_ac == ac_m.upper():
                        for dev_kw in ["OVEN", "CHILLER", "FRIDGE", "FAUCET", "VENT VALVE", "TOILET", "BOILER", "COFFEE"]:
                            if dev_kw in dev_context and dev_kw in it_dev:
                                matched_it = it
                                break
                    if matched_it:
                        break

            # Fallback: đối chiếu theo Tàu
            if not matched_it:
                for it in sheet1_items:
                    if str(it.get("AC") or "").strip().upper() == ac_m.upper():
                        matched_it = it
                        break

            if not matched_it:
                continue

            is_kp = any(k in act_m.upper() for k in ["KP", "KHẮC PHỤC"])
            plan_action = "RECTIFY ADD" if is_kp else "T/S ADD"
            date_clean = f"{dt_m}/26" if len(dt_m.split("/")) == 2 else dt_m

            odt_val = matched_it.get("OPEN DATE")
            odt_str = (
                odt_val.strftime("%d/%m/%y")
                if isinstance(odt_val, datetime)
                else str(odt_val or "")
            )

            results.append(
                {
                    "WO": str(matched_it.get("WO") or ""),
                    "AC": str(matched_it.get("AC") or ""),
                    "OPEN_DATE": odt_str,
                    "DEFECT": str(matched_it.get("Description") or matched_it.get("Remarks") or ""),
                    "PLAN": plan_action,
                    "DATE": date_clean,
                    "STATION": sta_m.upper(),
                    "ORIGIN_SENTENCE": line_str,
                }
            )

    return results


def apply_table_5(doc: docx.Document, plan_items: List[Dict]):
    if len(doc.tables) <= 5:
        raise ValueError("Không tìm thấy Table 5 trong file Word!")
    t5 = doc.tables[5]
    if len(t5.rows) < 2:
        raise ValueError("Table 5 không đủ dòng mẫu!")

    template_row_tr = copy.deepcopy(t5.rows[1]._tr)
    while len(t5.rows) > 1:
        t5._tbl.remove(t5.rows[1]._tr)

    for item in plan_items:
        new_tr = copy.deepcopy(template_row_tr)
        t5._tbl.append(new_tr)
        row = t5.rows[-1]

        set_cell(row.cells[0], item["WO"], WD_ALIGN_PARAGRAPH.LEFT)
        set_cell(row.cells[1], item["AC"], WD_ALIGN_PARAGRAPH.CENTER)
        set_cell(row.cells[2], item["OPEN_DATE"], WD_ALIGN_PARAGRAPH.CENTER)
        set_cell(row.cells[3], item["DEFECT"], WD_ALIGN_PARAGRAPH.LEFT)
        set_cell(row.cells[4], item["PLAN"], WD_ALIGN_PARAGRAPH.CENTER)
        set_cell(row.cells[5], item["DATE"], WD_ALIGN_PARAGRAPH.CENTER)
        set_cell(row.cells[6], item["STATION"], WD_ALIGN_PARAGRAPH.CENTER)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    args = parse_args()

    print("=" * 65)
    print(f"  PHA 2: CẬP NHẬT BẢNG 5 (KẾ HOẠCH TUẦN {args.week + 1}) TỪ BẢNG 1")
    print("=" * 65)

    target_word, local_word, network_word, target_excel = find_files(
        args.week, args.docx, args.excel
    )
    print(f"[1/4] Đọc dữ liệu từ file Word: {target_word}")
    print(f"      File Excel nguồn:        {target_excel.name}")

    sheet1_items = load_sheet1_items(target_excel)
    existing_wos = {str(it.get("WO") or "").strip() for it in sheet1_items}
    gsheet_items = load_gsheet_items()
    added_from_gsheet = 0
    for it in gsheet_items:
        wo = str(it.get("WO") or "").strip()
        if wo and wo not in existing_wos:
            sheet1_items.append(it)
            existing_wos.add(wo)
            added_from_gsheet += 1
    print(f"[2/4] Đã nạp {len(sheet1_items)} item ADD CLDV (Sheet1 + {added_from_gsheet} bổ sung từ MAIN1).")

    doc = docx.Document(target_word)
    plan_items = extract_plan_from_table_1(doc, sheet1_items)

    if not plan_items:
        print("[!] Không tìm thấy câu nào khớp cú pháp (Tàu + Mã ADD + KP/TS + Trạm + Ngày) trong Bảng 1!")
        print("    Vui lòng kiểm tra lại cột Giải pháp của Bảng 1 trên Word.")
        sys.exit(1)

    print(f"[3/4] Đã trích xuất thành công {len(plan_items)} câu hành động từ Bảng 1:")
    for idx, p in enumerate(plan_items, start=1):
        print(f"      {idx}. [{p['AC']}] WO {p['WO']} | {p['PLAN']} tại {p['STATION']} ngày {p['DATE']}")

    apply_table_5(doc, plan_items)

    # Lưu file local
    doc.save(local_word)
    print(f"[4/4] [THÀNH CÔNG] Đã lưu file Word cục bộ: {local_word.resolve()}")

    # Đồng bộ lên ổ mạng nếu có kết nối
    try:
        if network_word.parent.exists():
            shutil.copy2(local_word, network_word)
            print(f"      [THÀNH CÔNG] Đã đồng bộ lên ổ mạng CiTPD: {network_word}")
    except Exception as e:
        print(f"      [Cảnh báo] Chưa đồng bộ lên mạng được ({e}). File cục bộ đã sẵn sàng.")

    print("=" * 65)


if __name__ == "__main__":
    main()
