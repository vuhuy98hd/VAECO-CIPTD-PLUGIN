#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Module 3 (Version T12): update_plan_table_t12.py
Pha 2: Đọc cột Giải Pháp của Bảng 1 (file Word T12) sau khi kỹ sư rà soát/chỉnh sửa,
đối chiếu với 'Sheet1' trong SO LIEU BAO CAO.xlsx (fallback MAIN1 nếu thiếu),
sau đó ghi đè Bảng 5 (Kế hoạch kiểm tra, khắc phục ADD ảnh hưởng CLDV tuần tới).
"""

import argparse
import copy
import csv
import io
import re
import sys
import urllib.request
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional

import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt
import openpyxl

FONT_FAMILY = "Times New Roman"
SIZE_BODY = Pt(12)

DEFAULT_GSHEET_URL = (
    "https://docs.google.com/spreadsheets/d/1h--7S7f4idpAiwg2Vsia-09dCJyeV0mZOC8K3rZ5gGY/export?format=csv&gid=148593767"
)


def parse_args():
    parser = argparse.ArgumentParser(
        description="T12 Pha 2: Cập nhật Bảng 5 từ cột Giải Pháp Bảng 1."
    )
    parser.add_argument("--week", type=int, required=True, help="Số tuần báo cáo (VD: 50)")
    parser.add_argument("--docx", required=True, help="Đường dẫn file Word báo cáo")
    parser.add_argument("--excel", default="SO LIEU BAO CAO.xlsx", help="File Excel chứa Sheet1")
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


def load_sheet1_items(excel_path: Path) -> List[Dict]:
    if not excel_path.exists():
        return []
    wb = openpyxl.load_workbook(excel_path, data_only=True)
    if "Sheet1" not in wb.sheetnames:
        return []
    ws = wb["Sheet1"]
    headers = [ws.cell(1, c).value for c in range(1, ws.max_column + 1)]
    items = []
    for r in range(2, ws.max_row + 1):
        row_dict = {}
        for c, h in enumerate(headers, start=1):
            if h:
                row_dict[str(h).strip()] = ws.cell(r, c).value
        if row_dict.get("WO"):
            items.append(row_dict)
    return items


def load_gsheet_items() -> List[Dict]:
    try:
        req = urllib.request.Request(DEFAULT_GSHEET_URL, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = resp.read().decode("utf-8-sig", errors="ignore")
        reader = csv.DictReader(io.StringIO(data))
        return [{k.strip(): v for k, v in r.items() if k} for r in reader if r.get("WO")]
    except Exception as e:
        print(f"[Cảnh báo] Không tải được fallback từ MAIN1: {e}")
        return []


def extract_plan_from_table_1(doc: docx.Document, lookup_items: List[Dict]) -> List[Dict]:
    t1 = doc.tables[1]
    results = []
    pattern_with_code = re.compile(
        r"([A-Z]\d{3})\s+(?:ADD\s+)?(C/\s*\d+|[BC]\d{3,4})[:\s]+.*?(KP|Khắc phục|T/?S)\b.*?(HAN|SGN)\s+(\d{1,2}/\d{1,2}(?:/\d{2,4})?)",
        re.IGNORECASE,
    )
    pattern_no_code = re.compile(
        r"([A-Z]\d{3})[:\s]+.*?(KP|Khắc phục|T/?S)\b.*?(HAN|SGN)\s+(\d{1,2}/\d{1,2}(?:/\d{2,4})?)",
        re.IGNORECASE,
    )

    for r in t1.rows[1:]:
        if len(r.cells) <= 4:
            continue
        dev_context = r.cells[2].text.strip().upper()
        for line in r.cells[4].text.split("\n"):
            line_str = line.strip()
            if not line_str:
                continue
            m1 = pattern_with_code.search(line_str)
            m2 = pattern_no_code.search(line_str)
            if m1:
                ac_m, code_m, act_m, sta_m, dt_m = m1.groups()
            elif m2:
                ac_m, act_m, sta_m, dt_m = m2.groups()
                code_m = None
            else:
                continue

            matched = None
            if code_m:
                code_norm = re.sub(r"\s+", "", code_m.upper())
                code_clean = code_norm.replace("C/", "").lstrip("C").strip()
                for it in lookup_items:
                    if str(it.get("AC") or "").strip().upper() != ac_m.upper():
                        continue
                    it_desc = str(it.get("Description") or "").upper()
                    it_wo = str(it.get("WO") or "").strip().upper()
                    if code_norm in it_desc or code_clean in it_desc or code_clean in it_wo:
                        matched = it
                        break

            if not matched and dev_context:
                for it in lookup_items:
                    if str(it.get("AC") or "").strip().upper() != ac_m.upper():
                        continue
                    it_dev = str(it.get("CHI TIẾT/THIẾT BỊ ẢNH HƯỞNG") or "").upper()
                    if any(kw in dev_context and kw in it_dev for kw in ["OVEN", "CHILLER", "FAUCET", "VENT VALVE", "TOILET", "BOILER"]):
                        matched = it
                        break

            if not matched:
                for it in lookup_items:
                    if str(it.get("AC") or "").strip().upper() == ac_m.upper():
                        matched = it
                        break

            if not matched:
                continue

            is_kp = any(k in act_m.upper() for k in ["KP", "KHẮC PHỤC"])
            odt_val = matched.get("OPEN DATE")
            odt_str = odt_val.strftime("%d/%m/%y") if isinstance(odt_val, datetime) else str(odt_val or "")
            date_clean = f"{dt_m}/26" if len(dt_m.split("/")) == 2 else dt_m

            results.append({
                "WO": str(matched.get("WO") or ""),
                "AC": str(matched.get("AC") or ""),
                "OPEN_DATE": odt_str,
                "DEFECT": str(matched.get("Description") or matched.get("Remarks") or ""),
                "PLAN": "RECTIFY ADD" if is_kp else "T/S ADD",
                "DATE": date_clean,
                "STATION": sta_m.upper(),
            })
    return results


def apply_table_5(doc: docx.Document, plan_items: List[Dict]):
    t5 = doc.tables[5]
    template_tr = copy.deepcopy(t5.rows[1]._tr)
    while len(t5.rows) > 1:
        t5._tbl.remove(t5.rows[1]._tr)
    for it in plan_items:
        t5._tbl.append(copy.deepcopy(template_tr))
        row = t5.rows[-1]
        set_cell(row.cells[0], it["WO"], WD_ALIGN_PARAGRAPH.LEFT)
        set_cell(row.cells[1], it["AC"], WD_ALIGN_PARAGRAPH.CENTER)
        set_cell(row.cells[2], it["OPEN_DATE"], WD_ALIGN_PARAGRAPH.CENTER)
        set_cell(row.cells[3], it["DEFECT"], WD_ALIGN_PARAGRAPH.LEFT)
        set_cell(row.cells[4], it["PLAN"], WD_ALIGN_PARAGRAPH.CENTER)
        set_cell(row.cells[5], it["DATE"], WD_ALIGN_PARAGRAPH.CENTER)
        set_cell(row.cells[6], it["STATION"], WD_ALIGN_PARAGRAPH.CENTER)


def parse_int_safe(val) -> Optional[int]:
    if val is None:
        return None
    s = str(val).strip().replace(",", "")
    if re.fullmatch(r"[+-]?\d+", s):
        return int(s)
    return None


def signed_delta_str(val: int) -> str:
    return f"+{val}" if val > 0 else str(val)


def recalc_table_0_formulas(doc: docx.Document) -> List[str]:
    """Đọc các số kỹ sư vừa fill vào Bảng 0 (1.2, 4.2, 2.2) và tính trực tiếp 1.6, 4.6, 5.2."""
    if not doc.tables:
        return []
    t0 = doc.tables[0]
    row_by_stt = {}
    for r in t0.rows:
        stt = r.cells[0].text.strip()
        if stt and stt not in row_by_stt:
            row_by_stt[stt] = r

    def _get(stt: str) -> Optional[int]:
        r = row_by_stt.get(stt)
        return parse_int_safe(r.cells[-1].text) if r is not None else None

    def _set(stt: str, val: str, bold: bool = False):
        r = row_by_stt.get(stt)
        if r is not None:
            cell = r.cells[-1]
            set_cell(cell, val, WD_ALIGN_PARAGRAPH.CENTER)
            cell.paragraphs[0].runs[0].bold = bold

    v_1_2, v_1_4 = _get("1.2"), _get("1.4")
    v_2_2 = _get("2.2")
    v_4_2, v_4_4 = _get("4.2"), _get("4.4")

    notes = []
    if v_1_2 is not None and v_1_4 is not None:
        v_1_6 = v_1_2 - v_1_4
        _set("1.6", str(v_1_6))
        notes.append(f"1.6 = {v_1_2} - {v_1_4} = {v_1_6}")
    if v_4_2 is not None and v_4_4 is not None:
        v_4_6 = v_4_2 - v_4_4
        _set("4.6", str(v_4_6))
        notes.append(f"4.6 = {v_4_2} - {v_4_4} = {v_4_6}")
    if v_4_2 is not None and v_2_2 is not None:
        v_5_2 = v_4_2 - v_2_2
        _set("5.2", signed_delta_str(v_5_2), bold=True)
        notes.append(f"5.2 = {v_4_2} - {v_2_2} = {signed_delta_str(v_5_2)}")
    return notes


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    args = parse_args()
    docx_path = Path(args.docx)
    excel_path = Path(args.excel)
    if not excel_path.is_absolute():
        excel_path = Path(__file__).parent / excel_path

    print(f"[Pha 2 T12] Đọc Bảng 0 & Bảng 1 từ: {docx_path.name}")
    sheet1_items = load_sheet1_items(excel_path)
    print(f"            Đã nạp {len(sheet1_items)} dòng từ Sheet1 ({excel_path.name}).")
    if len(sheet1_items) < 5:
        extra = load_gsheet_items()
        print(f"            Nạp bổ sung {len(extra)} dòng từ MAIN1.")
        sheet1_items.extend(extra)

    doc = docx.Document(str(docx_path))

    # Tự động tính trực tiếp các ô công thức Bảng 0 sau khi kỹ sư đã fill 1.2, 4.2
    recalc_notes = recalc_table_0_formulas(doc)
    changed = False
    if recalc_notes:
        changed = True
        print("            Đã tính trực tiếp Bảng 0:")
        for n in recalc_notes:
            print(f"              • {n}")

    plan = extract_plan_from_table_1(doc, sheet1_items)
    print(f"            Nhận diện được {len(plan)} dòng kế hoạch cho Bảng 5.")
    if plan:
        apply_table_5(doc, plan)
        changed = True
    else:
        print("[!] Không nhận diện được câu cú pháp nào trong Bảng 1 — giữ nguyên Bảng 5.")

    if changed:
        doc.save(str(docx_path))
        print(f"[OK] Đã lưu cập nhật vào {docx_path.name}.")


if __name__ == "__main__":
    main()
