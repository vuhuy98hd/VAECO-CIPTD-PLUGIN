#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Module 2 (Version T12): generate_weekly_report_t12.py
Sinh báo cáo tuần Word (.docx) bám sát form mới:
  BAO CAO TUAN 50-2026 TO GALA (final).docx
và nguồn dữ liệu mới:
  SO LIEU BAO CAO.xlsx (sheet 'BC Tuan REv T12' và 'Sheet1').

Quy tắc Bảng 0 (38 dòng, 6 nhóm I–VI):
- 1.2, 3.1 (CLDV), 3.2 (CLDV), 4.2: User tự fill (mặc định '[TỰ FILL]', trừ khi truyền cờ hoặc đã là số).
- 1.6 = 1.2 - 1.4 (tự tính nếu 1.2 là số, ngược lại để '[=1.2-1.4]').
- 2.2 = mục 6.2 từ báo cáo kỳ trước (--template).
- 3.4 = lấy trực tiếp từ metadata MAIN1 (ADD ảnh hưởng CLDV, OPEN DATE cột C trong kỳ báo cáo).
- 4.6 = 4.2 - 4.4 (tự tính nếu 4.2 là số, ngược lại để '[=4.2-4.4]').
- 1.5 = 1.1 - 1.3; 4.5 = 4.1 - 4.3.
- 5.1..5.4 = IV - II (có dấu +/-).

4 Biểu đồ Word (liên kết 'BC Tuan REv T12', cửa sổ N tuần gần nhất, mặc định 7 tuần trong khoảng 6–8 tuần):
- chart1.xml: Hỏng hóc PHÁT SINH (Block 1: R2, R3, R4)
- chart2.xml: ADD (Block 2: R2, R3, R4)
- chart3.xml: item HỎNG HÓC cldv theo đội tàu (Block 3: R31..R34)
- chart4.xml: ITEM HỎNG HÓC CLDV (Block 4: R31..R33)
"""

import argparse
import copy
import csv
import json
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt
import openpyxl

ANCHOR_WEEK = 43
ANCHOR_START_DATE = datetime(2026, 10, 15)
DEFAULT_CHART_WEEKS = 7  # Chuẩn 6–8 tuần gần nhất

DEFAULT_GSHEET_URL = (
    "https://docs.google.com/spreadsheets/d/1h--7S7f4idpAiwg2Vsia-09dCJyeV0mZOC8K3rZ5gGY/export?format=csv&gid=148593767"
)

SHEET_REV = "BC Tuan REv T12"
SHEET_DETAIL = "Sheet1"

FONT_FAMILY = "Times New Roman"
SIZE_BODY = Pt(12)

NS_C = "http://schemas.openxmlformats.org/drawingml/2006/chart"
NS_A = "http://schemas.openxmlformats.org/drawingml/2006/main"
NS_R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
ET.register_namespace("c", NS_C)
ET.register_namespace("a", NS_A)
ET.register_namespace("r", NS_R)

COMMON_DEFECT_NAMES = {
    "OVEN": "Hỏng lò nướng",
    "CHILLER": "Hỏng tủ rượu / tủ làm mát",
    "FRIDGE": "Hỏng tủ làm mát (Fridge)",
    "FAUCET": "Faucet leak nước / hỏng vòi nước",
    "VENT VALVE": "Leak nước do vent valve bị leak",
    "TOILET ASSY": "Hỏng toilet assy / van xả toilet",
    "COFFEE MAKER": "Hỏng máy pha cà phê",
    "BOILER": "Hỏng bình đun nước nóng (Water Boiler)",
    "DRAIN VALVE": "Hỏng van xả drain valve",
    "LATCH DOOR": "Hỏng khóa chốt cửa lavatory",
}


def parse_args():
    parser = argparse.ArgumentParser(
        description="T12 - Sinh báo cáo tuần Word (.docx) bám sát form mới T50."
    )
    parser.add_argument("--week", type=int, required=True, help="Số tuần cần lập báo cáo (VD: 50)")
    parser.add_argument("--excel", default="SO LIEU BAO CAO.xlsx", help="File Excel số liệu mới")
    parser.add_argument(
        "--template",
        default="BAO CAO TUAN 50-2026 TO GALA (final).docx",
        help="File Word mẫu kỳ trước (dùng cả layout và đọc mục 6.2 -> 2.2)",
    )
    parser.add_argument("--out", default=None, help="Tên file Word đầu ra")
    parser.add_argument(
        "--chart-weeks",
        type=int,
        default=DEFAULT_CHART_WEEKS,
        help="Số tuần gần nhất hiển thị trên 4 biểu đồ (mặc định: 7, nên chọn 6–8)",
    )
    parser.add_argument(
        "--item-3-4",
        type=int,
        default=None,
        help="Ghi đè thủ công mục 3.4 (mặc định đọc từ .t12_meta_w<W>.json hoặc tải MAIN1)",
    )
    parser.add_argument("--item-1-2", type=int, default=None, help="Tùy chọn nhập sẵn mục 1.2")
    parser.add_argument("--item-4-2", type=int, default=None, help="Tùy chọn nhập sẵn mục 4.2")
    parser.add_argument("--item-3-1-cldv", type=int, default=None, help="Tùy chọn nhập sẵn mục 3.1 (ảnh hưởng CLDV)")
    parser.add_argument("--item-3-2-cldv", type=int, default=None, help="Tùy chọn nhập sẵn mục 3.2 (ảnh hưởng CLDV)")
    parser.add_argument(
        "--interactive",
        action="store_true",
        help="Hỏi nhập trực tiếp 1.2, 4.2, 3.1b, 3.2b trên terminal để tính ngay 1.6, 4.6, 5.2",
    )
    return parser.parse_args()


def calculate_week_range(week: int) -> Tuple[datetime, datetime]:
    delta_weeks = week - ANCHOR_WEEK
    start_dt = ANCHOR_START_DATE + timedelta(weeks=delta_weeks)
    end_dt = start_dt + timedelta(days=6)
    return start_dt, end_dt


def signed_delta_str(val: int) -> str:
    return f"+{val}" if val > 0 else str(val)


def parse_int_safe(val) -> Optional[int]:
    if val is None:
        return None
    if isinstance(val, (int, float)):
        return int(round(val))
    s = str(val).strip().replace(",", "")
    if re.fullmatch(r"[+-]?\d+", s):
        return int(s)
    return None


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


def set_run_font(run, font_name=FONT_FAMILY, size=SIZE_BODY, bold=None):
    run.font.name = font_name
    run.font.size = size
    if bold is not None:
        run.bold = bold


def set_cell_formatted_text(cell, text: str, bold=None, align=None, size=SIZE_BODY):
    text = "" if text is None else str(text)
    if not cell.paragraphs:
        cell.add_paragraph()
    p = cell.paragraphs[0]
    if align is not None:
        p.alignment = align

    orig_bold = p.runs[0].bold if (p.runs and p.runs[0].bold is not None) else False
    target_bold = bold if bold is not None else orig_bold

    if p.runs:
        p.runs[0].text = text
        set_run_font(p.runs[0], font_name=FONT_FAMILY, size=size, bold=target_bold)
        for r in list(p.runs[1:]):
            r._r.getparent().remove(r._r)
    else:
        run = p.add_run(text)
        set_run_font(run, font_name=FONT_FAMILY, size=size, bold=target_bold)

    for p_extra in list(cell.paragraphs[1:]):
        p_extra._p.getparent().remove(p_extra._p)


def find_week_col_in_row(ws, row: int, week: int, min_col: int = 2, max_col: Optional[int] = None) -> Optional[int]:
    label = f"T{week}".upper()
    end_c = max_col or ws.max_column
    for c in range(min_col, end_c + 1):
        val = ws.cell(row, c).value
        if val is not None and str(val).strip().upper() == label:
            return c
    return None


def get_prev_report_6_2(doc: Document) -> Optional[int]:
    """Đọc mục 6.2 (Item hỏng hóc tồn) từ Bảng 0 của báo cáo kỳ trước."""
    if not doc.tables:
        return None
    t0 = doc.tables[0]
    for r in t0.rows:
        stt = r.cells[0].text.strip()
        if stt == "6.2":
            return parse_int_safe(r.cells[-1].text.strip())
    return None


def fetch_3_4_from_main1(start_dt: datetime, end_dt: datetime) -> Optional[int]:
    """Fallback: tính mục 3.4 trực tiếp từ Google Sheets MAIN1."""
    try:
        req = urllib.request.Request(DEFAULT_GSHEET_URL, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as resp:
            raw = resp.read().decode("utf-8-sig", errors="ignore")
        reader = csv.DictReader(raw.splitlines())
        reader.fieldnames = [str(c).strip() for c in (reader.fieldnames or [])]
        cnt = 0
        for row in reader:
            team = str(row.get("PHÂN TRÁCH NHIỆM TỔ (sơ bộ)", "")).lower()
            if not any(k in team for k in ("lavatory", "galley", "gala")):
                continue
            impact = str(row.get("MUC DO ANH HUONG", "")).strip().lower()
            if ("ảnh hưởng cldv" not in impact) or ("không" in impact):
                continue
            odt = parse_date(row.get("OPEN DATE", ""))
            if odt and start_dt <= odt <= end_dt:
                cnt += 1
        return cnt
    except Exception as e:
        print(f"[Cảnh báo] Không tải được mục 3.4 từ MAIN1: {e}")
        return None


def load_sheet1_items(wb_val) -> List[Dict]:
    if SHEET_DETAIL not in wb_val.sheetnames:
        return []
    ws = wb_val[SHEET_DETAIL]
    if ws.max_row < 2:
        return []
    headers = [ws.cell(1, c).value for c in range(1, ws.max_column + 1)]
    items = []
    for r in range(2, ws.max_row + 1):
        d = {}
        for c, h in enumerate(headers, start=1):
            if h:
                d[str(h).strip()] = ws.cell(r, c).value
        if d.get("WO"):
            items.append(d)
    return items


def eval_rev_cell(ws_v, ws_f, r: int, c: int) -> Optional[float]:
    """Đọc giá trị ô số liệu; nếu formula bị openpyxl mất cache khi save thì tự tính +, - cơ bản."""
    v = ws_v.cell(r, c).value
    if isinstance(v, (int, float)):
        return float(v)
    vf = ws_f.cell(r, c).value
    if isinstance(vf, str) and vf.startswith("="):
        expr = vf[1:].strip()
        m_add = re.fullmatch(r"([A-Z]+)(\d+)\s*([+-])\s*([A-Z]+)(\d+)", expr, re.IGNORECASE)
        if m_add:
            c1, r1, op, c2, r2 = m_add.groups()
            v1 = eval_rev_cell(ws_v, ws_f, int(r1), openpyxl.utils.column_index_from_string(c1.upper())) or 0.0
            v2 = eval_rev_cell(ws_v, ws_f, int(r2), openpyxl.utils.column_index_from_string(c2.upper())) or 0.0
            return v1 + v2 if op == "+" else v1 - v2
    return None


def read_rev_block_series(
    ws_v, ws_f, header_row: int, value_rows: List[int], min_col: int, max_col: int, end_week: int, num_weeks: int
) -> Tuple[int, int, List[str], Dict[int, List[Optional[float]]]]:
    """Trả về (c_start, c_end, categories, {row_idx: [vals...]}) cho cửa sổ num_weeks gần nhất đến end_week."""
    c_end = find_week_col_in_row(ws_v, header_row, end_week, min_col=min_col, max_col=max_col)
    if not c_end:
        raise ValueError(f"Không tìm thấy cột T{end_week} ở dòng {header_row} (cols {min_col}..{max_col}).")
    c_start = max(min_col, c_end - num_weeks + 1)
    # Bỏ các cột không có nhãn tuần hợp lệ ở đầu
    while c_start < c_end:
        lbl = ws_v.cell(header_row, c_start).value
        if lbl is not None and str(lbl).strip().upper().startswith("T"):
            break
        c_start += 1

    cats = [str(ws_v.cell(header_row, c).value or "").strip() for c in range(c_start, c_end + 1)]
    series_vals: Dict[int, List[Optional[float]]] = {}
    for r in value_rows:
        vals = [eval_rev_cell(ws_v, ws_f, r, c) for c in range(c_start, c_end + 1)]
        series_vals[r] = vals
    return c_start, c_end, cats, series_vals


def update_headings(doc: Document, week: int, start_dt: datetime, end_dt: datetime):
    """Cập nhật tiêu đề tuần & khoảng ngày (đồng thời sửa lỗi P002 lệch tuần nếu có)."""
    next_week = week + 1
    for p in doc.paragraphs:
        txt = p.text.strip()
        if not txt:
            continue
        new_txt = txt
        if re.search(r"Tuần\s+\d+\s+năm\s+2026", txt, flags=re.IGNORECASE):
            new_txt = f"Tuần {week} năm 2026 (từ {start_dt.strftime('%d/%m/%Y')} đến {end_dt.strftime('%d/%m/%Y')})"
        elif txt.startswith("Tình trạng hoạt động của tổ GALA tuần"):
            new_txt = f"Tình trạng hoạt động của tổ GALA tuần {week}:"
        elif txt.startswith("Kết quả thực hiện tuần"):
            new_txt = f"Kết quả thực hiện tuần {week}"
        elif "Các vấn đề phát sinh trong tuần" in txt:
            new_txt = re.sub(r"tuần\s+\d+", f"tuần {week}", txt, flags=re.IGNORECASE)
        elif "Kế hoạch công việc tuần" in txt:
            new_txt = re.sub(r"tuần\s+\d+", f"tuần {next_week}", txt, flags=re.IGNORECASE)
        elif "Kế hoạch kiểm tra, khắc phục ADD ảnh hưởng CLDV tuần" in txt:
            new_txt = re.sub(r"tuần\s+\d+", f"tuần {next_week}", txt, flags=re.IGNORECASE)

        if new_txt != txt:
            if p.runs:
                p.runs[0].text = new_txt
                for r in list(p.runs[1:]):
                    r._r.getparent().remove(r._r)
            else:
                p.add_run(new_txt)


def update_table_0_t12(table, values: Dict[int, str]):
    """Ghi đè cột Số lượng (cột cuối) theo đúng chỉ số dòng 38-row của form mới T12."""
    for row_idx, text_val in values.items():
        if row_idx < len(table.rows):
            cell = table.rows[row_idx].cells[-1]
            set_cell_formatted_text(cell, text=text_val, bold=(row_idx in {29, 30, 31, 32}), align=WD_ALIGN_PARAGRAPH.CENTER)


def update_table_1_dynamic(table, week: int, prev_week: int, delta_add: int, delta_item: int, open_items: List[Dict]):
    """Cập nhật dòng 1–2 và dựng lại các dòng chi tiết theo đội tàu (anti-stretch merge)."""
    add_trend = "giảm" if delta_add < 0 else ("tăng" if delta_add > 0 else "không đổi")
    add_txt = f"Tuần {week} {add_trend} {abs(delta_add)} ADD so với tuần {prev_week}"
    if len(table.rows) > 1 and len(table.rows[1].cells) >= 3:
        set_cell_formatted_text(table.rows[1].cells[2], add_txt, bold=False, align=WD_ALIGN_PARAGRAPH.LEFT)

    item_trend = "giảm" if delta_item < 0 else ("tăng" if delta_item > 0 else "không đổi")
    item_txt = f"Tuần {week} item CLDV {item_trend} {abs(delta_item)} Items so với tuần {prev_week}"
    if len(table.rows) > 2 and len(table.rows[2].cells) >= 3:
        set_cell_formatted_text(table.rows[2].cells[2], item_txt, bold=False, align=WD_ALIGN_PARAGRAPH.LEFT)

    if not open_items:
        # Không có Sheet1 chi tiết -> giữ nguyên phần chi tiết đội tàu mẫu để tránh mất dữ liệu khi test
        return

    fleet_device_map = defaultdict(lambda: defaultdict(list))
    for it in open_items:
        ac_type = str(it.get("AC TYPE") or "").strip().upper()
        target_fleet = "OTHER"
        for fl in ["A321", "A350", "B787", "A320"]:
            if fl in ac_type:
                target_fleet = fl
                break

        dev = str(it.get("CHI TIẾT/THIẾT BỊ ẢNH HƯỞNG") or "").strip()
        if not dev:
            rem = str(it.get("Remarks") or it.get("Description") or "").upper()
            for cand in ["OVEN", "CHILLER", "FRIDGE", "FAUCET", "VENT VALVE", "TOILET ASSY", "COFFEE MAKER", "BOILER", "LATCH DOOR"]:
                if cand in rem:
                    dev = cand
                    break
            if not dev:
                dev = "OTHER"
        dev_clean = dev.replace("GAL.", "").replace("LAV.", "").strip().upper()
        fleet_device_map[target_fleet][dev_clean].append(it)

    template_tr = copy.deepcopy(table.rows[3]._tr)
    while len(table.rows) > 3:
        table._tbl.remove(table.rows[3]._tr)

    stt_num = 3
    for fleet in ["A321", "A350", "B787", "A320", "OTHER"]:
        dev_map = fleet_device_map.get(fleet)
        if not dev_map:
            continue
        fleet_total = sum(len(v) for v in dev_map.values())
        start_row_idx = len(table.rows)

        for dev_name, items in dev_map.items():
            new_tr = copy.deepcopy(template_tr)
            table._tbl.append(new_tr)
            row = table.rows[-1]

            set_cell_formatted_text(row.cells[0], str(stt_num), bold=False, align=WD_ALIGN_PARAGRAPH.CENTER)
            set_cell_formatted_text(row.cells[1], f"Item CLDV đội tàu {fleet} ({fleet_total})", bold=False, align=WD_ALIGN_PARAGRAPH.LEFT)
            set_cell_formatted_text(row.cells[2], f"{dev_name} ({len(items)} item)", bold=False, align=WD_ALIGN_PARAGRAPH.LEFT)
            cause = COMMON_DEFECT_NAMES.get(dev_name, f"Hỏng {dev_name.lower()}")
            set_cell_formatted_text(row.cells[3], cause, bold=False, align=WD_ALIGN_PARAGRAPH.LEFT)

            notes = []
            for it in items:
                ac = str(it.get("AC") or "").strip()
                rem = str(it.get("Remarks") or "").strip()
                plan = str(it.get("Kế hoạch khắc phục") or "").strip()
                sol = str(it.get("VƯỚNG MẮC/GIẢI PHÁP") or "").strip()
                m = re.search(r"(C/\s*\d+|[BC]\d{3,4})", rem)
                add_code = m.group(1).replace(" ", "") if m else ""
                if plan:
                    notes.append(f"{ac} {add_code}: {plan.replace(chr(10), ' ').strip()}" if add_code else f"{ac}: {plan.replace(chr(10), ' ').strip()}")
                elif sol:
                    notes.append(f"{ac} {add_code} {sol.replace(chr(10), ' ').strip()}" if add_code else f"{ac}: {sol.replace(chr(10), ' ').strip()}")
                else:
                    notes.append(f"{ac} {add_code} Chờ vật tư / Theo dõi KH".strip())
            set_cell_formatted_text(row.cells[4], "\n".join(dict.fromkeys(notes)), bold=False, align=WD_ALIGN_PARAGRAPH.LEFT)

        end_row_idx = len(table.rows) - 1
        if end_row_idx > start_row_idx:
            c_stt = table.cell(start_row_idx, 0)
            c_flt = table.cell(start_row_idx, 1)
            c_stt.merge(table.cell(end_row_idx, 0))
            c_flt.merge(table.cell(end_row_idx, 1))
            set_cell_formatted_text(c_stt, str(stt_num), bold=False, align=WD_ALIGN_PARAGRAPH.CENTER)
            set_cell_formatted_text(c_flt, f"Item CLDV đội tàu {fleet} ({fleet_total})", bold=False, align=WD_ALIGN_PARAGRAPH.LEFT)
        stt_num += 1


def patch_chart_xml(xml_bytes: bytes, sheet_name: str, header_row: int, c_start: int, c_end: int, cats: List[str], ser_rows: List[int], ser_vals: Dict[int, List[Optional[float]]]) -> bytes:
    """Cập nhật cả công thức <c:f> và cache <c:strCache> / <c:numCache> cho 1 biểu đồ OpenXML."""
    root = ET.fromstring(xml_bytes)
    start_l = openpyxl.utils.get_column_letter(c_start)
    end_l = openpyxl.utils.get_column_letter(c_end)
    cat_ref = f"'{sheet_name}'!${start_l}${header_row}:${end_l}${header_row}"

    series_els = root.findall(f".//{{{NS_C}}}ser")
    for idx, ser_el in enumerate(series_els):
        if idx >= len(ser_rows):
            break
        r_idx = ser_rows[idx]
        val_ref = f"'{sheet_name}'!${start_l}${r_idx}:${end_l}${r_idx}"
        vals = ser_vals[r_idx]

        # Update category formula & strCache
        cat_el = ser_el.find(f"{{{NS_C}}}cat")
        if cat_el is not None:
            str_ref = cat_el.find(f"{{{NS_C}}}strRef")
            if str_ref is not None:
                f_el = str_ref.find(f"{{{NS_C}}}f")
                if f_el is not None:
                    f_el.text = cat_ref
                cache = str_ref.find(f"{{{NS_C}}}strCache")
                if cache is not None:
                    for ch in list(cache):
                        cache.remove(ch)
                    pt_cnt = ET.SubElement(cache, f"{{{NS_C}}}ptCount", {"val": str(len(cats))})
                    _ = pt_cnt
                    for pi, cval in enumerate(cats):
                        pt = ET.SubElement(cache, f"{{{NS_C}}}pt", {"idx": str(pi)})
                        v_el = ET.SubElement(pt, f"{{{NS_C}}}v")
                        v_el.text = str(cval)

        # Update value formula & numCache
        val_el = ser_el.find(f"{{{NS_C}}}val")
        if val_el is not None:
            num_ref = val_el.find(f"{{{NS_C}}}numRef")
            if num_ref is not None:
                f_el = num_ref.find(f"{{{NS_C}}}f")
                if f_el is not None:
                    f_el.text = val_ref
                cache = num_ref.find(f"{{{NS_C}}}numCache")
                if cache is not None:
                    fmt_el = cache.find(f"{{{NS_C}}}formatCode")
                    fmt_txt = fmt_el.text if fmt_el is not None else "General"
                    for ch in list(cache):
                        cache.remove(ch)
                    new_fmt = ET.SubElement(cache, f"{{{NS_C}}}formatCode")
                    new_fmt.text = fmt_txt
                    ET.SubElement(cache, f"{{{NS_C}}}ptCount", {"val": str(len(vals))})
                    for pi, nval in enumerate(vals):
                        if nval is None:
                            continue
                        pt = ET.SubElement(cache, f"{{{NS_C}}}pt", {"idx": str(pi)})
                        v_el = ET.SubElement(pt, f"{{{NS_C}}}v")
                        if abs(nval - round(nval)) < 1e-9:
                            v_el.text = str(int(round(nval)))
                        else:
                            v_el.text = str(nval)

    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def update_all_charts_in_docx(docx_path: Path, ws_v, ws_f, week: int, chart_weeks: int):
    """Mở gói .docx và cập nhật cả 4 biểu đồ liên kết sheet 'BC Tuan REv T12'."""
    chart_specs = {
        "word/charts/chart1.xml": (1, [2, 3, 4], 2, 40),       # Hỏng hóc PHÁT SINH (Block 1)
        "word/charts/chart2.xml": (1, [2, 3, 4], 43, 84),      # ADD (Block 2)
        "word/charts/chart3.xml": (30, [31, 32, 33, 34], 2, 40),  # Item CLDV theo đội tàu (Block 3)
        "word/charts/chart4.xml": (30, [31, 32, 33], 43, 84),  # ITEM HỎNG HÓC CLDV (Block 4)
    }

    tmp_path = docx_path.with_suffix(".tmp.docx")
    with zipfile.ZipFile(docx_path, "r") as zin, zipfile.ZipFile(tmp_path, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename in chart_specs:
                hdr_row, val_rows, min_c, max_c = chart_specs[item.filename]
                c_s, c_e, cats, ser_vals = read_rev_block_series(
                    ws_v, ws_f, hdr_row, val_rows, min_c, min(max_c, ws_v.max_column), week, chart_weeks
                )
                data = patch_chart_xml(data, SHEET_REV, hdr_row, c_s, c_e, cats, val_rows, ser_vals)
                print(f"      [Biểu đồ] {item.filename}: {cats[0]} -> {cats[-1]} ({len(cats)} tuần)")
            zout.writestr(item, data)
    tmp_path.replace(docx_path)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    args = parse_args()

    week = args.week
    prev_week = week - 1
    next_week = week + 1
    start_dt, end_dt = calculate_week_range(week)

    base_dir = Path(__file__).parent
    excel_path = Path(args.excel) if Path(args.excel).is_absolute() else (base_dir / args.excel)
    template_path = Path(args.template) if Path(args.template).is_absolute() else (base_dir / args.template)
    out_name = args.out or f"BAO CAO TUAN {week}-2026 TO GALA (T12 test).docx"
    out_path = Path(out_name) if Path(out_name).is_absolute() else (base_dir / out_name)

    print("=" * 68)
    print(f"  [T12] SINH BÁO CÁO TUẦN {week} ({start_dt.strftime('%d/%m/%Y')} -> {end_dt.strftime('%d/%m/%Y')})")
    print(f"  Excel:    {excel_path.name}")
    print(f"  Template: {template_path.name}")
    print(f"  Output:   {out_path.name}")
    print("=" * 68)

    wb_v = openpyxl.load_workbook(excel_path, data_only=True)
    wb_f = openpyxl.load_workbook(excel_path, data_only=False)
    ws_v = wb_v[SHEET_REV]
    ws_f = wb_f[SHEET_REV]

    # Cột cho từng block
    c1_w = find_week_col_in_row(ws_v, 1, week, 2, 40)
    c2_prev = find_week_col_in_row(ws_v, 1, prev_week, 43, ws_v.max_column)
    c2_w = find_week_col_in_row(ws_v, 1, week, 43, ws_v.max_column)
    c2_next = find_week_col_in_row(ws_v, 1, next_week, 43, ws_v.max_column)
    c4_prev = find_week_col_in_row(ws_v, 30, prev_week, 43, ws_v.max_column)
    c4_w = find_week_col_in_row(ws_v, 30, week, 43, ws_v.max_column)
    c4_next = find_week_col_in_row(ws_v, 30, next_week, 43, ws_v.max_column)

    # Nhóm I: Đầu kỳ (lấy từ tuần W-1)
    v_1_1 = int(ws_v.cell(3, c2_prev).value or 0)
    v_1_3 = int(ws_v.cell(31, c4_prev).value or 0)
    v_1_4 = int(ws_v.cell(32, c4_prev).value or 0)
    v_1_5 = v_1_1 - v_1_3
    # Nếu bật --interactive thì hỏi người dùng nhập ngay các mục tự fill
    v_1_2 = args.item_1_2
    v_4_2 = args.item_4_2
    v_3_1_cldv = args.item_3_1_cldv
    v_3_2_cldv = args.item_3_2_cldv
    if args.interactive:
        def _ask(label: str, cur: Optional[int]) -> Optional[int]:
            if cur is not None:
                return cur
            raw = input(f"  Nhập {label} (Enter để bỏ qua): ").strip()
            return parse_int_safe(raw)
        print("\n[Nhập nhanh các chỉ số tự fill để tính trực tiếp 1.6, 4.6, 5.2]")
        v_1_2 = _ask("1.2 (Item hỏng hóc tồn đầu kỳ)", v_1_2)
        v_4_2 = _ask("4.2 (Item hỏng hóc tồn cuối kỳ)", v_4_2)
        v_3_1_cldv = _ask("3.1b (Phát sinh - Hỏng hóc CLDV)", v_3_1_cldv)
        v_3_2_cldv = _ask("3.2b (Khắc phục ngay - Hỏng hóc CLDV)", v_3_2_cldv)

    v_1_6 = (v_1_2 - v_1_4) if v_1_2 is not None else None

    # Nhóm II: Mục tiêu kỳ (W)
    v_2_1 = int(ws_v.cell(4, c2_w).value or 0)
    v_2_3 = int(ws_v.cell(33, c4_w).value or 0)
    v_2_4 = v_2_3

    doc = Document(str(template_path))
    v_2_2 = get_prev_report_6_2(doc)  # Lấy từ mục 6.2 báo cáo kỳ trước!

    # Nhóm III: Trong kỳ (W)
    v_3_1_all = int(round(eval_rev_cell(ws_v, ws_f, 2, c1_w) or 0))
    v_3_2_all = int(round(eval_rev_cell(ws_v, ws_f, 3, c1_w) or 0))
    v_3_3 = int(round(eval_rev_cell(ws_v, ws_f, 4, c1_w) or 0))
    v_3_5 = int(round(eval_rev_cell(ws_v, ws_f, 2, c2_w) or 0))

    # Mục 3.4: ưu tiên --item-3-4 -> .t12_meta_w<W>.json -> tải trực tiếp từ MAIN1
    v_3_4 = args.item_3_4
    meta_file = base_dir / f".t12_meta_w{week}.json"
    if v_3_4 is None and meta_file.exists():
        meta = json.loads(meta_file.read_text(encoding="utf-8"))
        v_3_4 = meta.get("add_cldv_ps_3_4")
        print(f"[1/4] Đọc mục 3.4 từ {meta_file.name}: {v_3_4}")
    if v_3_4 is None:
        print("[1/4] Đang tải mục 3.4 trực tiếp từ Google Sheets MAIN1...")
        v_3_4 = fetch_3_4_from_main1(start_dt, end_dt)

    # Nhóm IV: Cuối kỳ (W)
    v_4_1 = int(ws_v.cell(3, c2_w).value or 0)
    v_4_3 = int(ws_v.cell(31, c4_w).value or 0)
    v_4_4 = int(ws_v.cell(32, c4_w).value or 0)
    v_4_5 = v_4_1 - v_4_3
    v_4_6 = (v_4_2 - v_4_4) if v_4_2 is not None else None

    # Nhóm V: So sánh IV vs II
    v_5_1 = signed_delta_str(v_4_1 - v_2_1)
    v_5_2 = signed_delta_str(v_4_2 - v_2_2) if (v_4_2 is not None and v_2_2 is not None) else "[=4.2-2.2]"
    v_5_3 = signed_delta_str(v_4_3 - v_2_3)
    v_5_4 = signed_delta_str(v_4_4 - v_2_4)

    # Nhóm VI: Mục tiêu kỳ tiếp theo (W+1)
    v_6_1 = int(ws_v.cell(4, c2_next).value or 0) if c2_next else v_2_1
    v_6_2 = v_2_2
    v_6_3 = int(ws_v.cell(33, c4_next).value or 0) if c4_next else v_2_3
    v_6_4 = v_6_3

    t0_values = {
        2: str(v_1_1),
        3: str(v_1_2) if v_1_2 is not None else "[TỰ FILL]",
        4: str(v_1_3),
        5: str(v_1_4),
        6: str(v_1_5),
        7: str(v_1_6) if v_1_6 is not None else "[=1.2-1.4]",
        9: str(v_2_1),
        10: str(v_2_2) if v_2_2 is not None else "[TỰ FILL]",
        11: str(v_2_3),
        12: str(v_2_4),
        14: str(v_3_1_all),
        15: str(v_3_1_cldv) if v_3_1_cldv is not None else "[TỰ FILL]",
        16: str(v_3_2_all),
        17: str(v_3_2_cldv) if v_3_2_cldv is not None else "[TỰ FILL]",
        18: str(v_3_3),
        19: str(v_3_4) if v_3_4 is not None else "[LỖI MAIN1]",
        20: str(v_3_5),
        22: str(v_4_1),
        23: str(v_4_2) if v_4_2 is not None else "[TỰ FILL]",
        24: str(v_4_3),
        25: str(v_4_4),
        26: str(v_4_5),
        27: str(v_4_6) if v_4_6 is not None else "[=4.2-4.4]",
        29: v_5_1,
        30: v_5_2,
        31: v_5_3,
        32: v_5_4,
        34: str(v_6_1),
        35: str(v_6_2) if v_6_2 is not None else "[TỰ FILL]",
        36: str(v_6_3),
        37: str(v_6_4),
    }

    update_headings(doc, week, start_dt, end_dt)
    update_table_0_t12(doc.tables[0], t0_values)
    print(f"[2/4] Đã cập nhật Bảng 0 (38 dòng, 6 nhóm I–VI). Mục 2.2={v_2_2}, 3.4={v_3_4}, 5.1={v_5_1}, 5.3={v_5_3}.")

    open_items = load_sheet1_items(wb_v)
    delta_add = v_4_1 - v_1_1
    delta_item = v_4_4 - v_1_4
    if len(doc.tables) > 1:
        update_table_1_dynamic(doc.tables[1], week, prev_week, delta_add, delta_item, open_items)
        print(f"[3/4] Đã cập nhật Bảng 1 (delta ADD={signed_delta_str(delta_add)}, delta Item CLDV={signed_delta_str(delta_item)}, {len(open_items)} item Sheet1).")

    doc.save(str(out_path))

    # Bước 4: Cập nhật 4 biểu đồ XML
    print(f"[4/4] Đang cập nhật 4 biểu đồ ({args.chart_weeks} tuần gần nhất từ '{SHEET_REV}')...")
    update_all_charts_in_docx(out_path, ws_v, ws_f, week, args.chart_weeks)
    wb_v.close()
    wb_f.close()
    print(f"\n[OK] Đã xuất báo cáo T12: {out_path}")


if __name__ == "__main__":
    main()
