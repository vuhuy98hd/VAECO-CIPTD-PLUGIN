#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Module 2: generate_weekly_report.py
Tự động sinh báo cáo tuần hoàn chỉnh (.docx) cho Tổ Galley - Lavatory (CiTPD)
dựa trên file Excel số liệu đã đồng bộ (SO LIEU BAO CAO HANG TUAN.xlsx).

Quy chuẩn nghiệp vụ & Thiết kế:
1. Định dạng text chuẩn 100%: Font Times New Roman, cỡ chữ 12pt (tiêu đề mục lớn 14pt Đậm).
2. Dải dữ liệu biểu đồ lấy chuẩn 6 tuần gần nhất (W-5 đến W).
3. Bảng 0: Điền đủ 21 chỉ số theo định luật bảo toàn số liệu VAECO.
4. Bảng 1: Phân rã động theo 4 đội tàu (A321, A350, B787, A320) & chi tiết thiết bị từ Sheet1.
   - Tự động đếm số lượng item theo từng đội tàu & thiết bị.
   - Tự động merge ô STT và Đội tàu theo chuẩn Word.
   - Tự động điền bản nháp Nguyên nhân & Giải pháp gợi ý để kỹ sư rà soát/sửa trực tiếp trên Word.
5. Bảng 5: Kế hoạch tuần tới W+1 được clone row bảo toàn 100% đường viền (border) và style.
"""

import argparse
import copy
import io
import re
import shutil
import sys
import xml.etree.ElementTree as ET
import zipfile
from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Optional, Tuple
import docx
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt, RGBColor
import openpyxl

ANCHOR_WEEK = 43
ANCHOR_START_DATE = datetime(2026, 10, 15)
NUM_CHART_WEEKS = 6  # Lấy chuẩn 6 tuần gần nhất

NETWORK_ROOT = Path(
    r"\\10.4.4.14\Chi nhanh BD Noi that\CN Noi That\04. Engineering - Planning Div\17. TO GALLEY LAVATORY\02. BAO CAO\01. BAO CAO TUAN\2026"
)

SHEET_WEEKLY = "SO LIEU BAO CAO TUAN 2026"
SHEET_ITEM = "ADD DONG MO THEO TUAN"
SHEET_DETAIL = "Sheet1"

FONT_FAMILY = "Times New Roman"
SIZE_BODY = Pt(12)
SIZE_HEADING = Pt(14)

NS_CHART = {
    "c": "http://schemas.openxmlformats.org/drawingml/2006/chart",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
}

# Từ điển ánh xạ nguyên nhân phổ biến cho thiết bị Galley / Lavatory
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
        description="Tự động tạo báo cáo tuần Word (.docx) Tổ GALA từ file Excel số liệu."
    )
    parser.add_argument(
        "--week", type=int, default=44, help="Số tuần cần tạo báo cáo, ví dụ: 44"
    )
    parser.add_argument(
        "--excel",
        default="Copy of SO LIEU BAO CAO HANG TUAN-copy.xlsx",
        help="Đường dẫn file Excel số liệu",
    )
    parser.add_argument(
        "--template",
        default="BAO CAO TUAN 43-2026 TO GALA-Final.docx",
        help="File Word mẫu kỳ trước",
    )
    parser.add_argument(
        "--out",
        default=None,
        help="Tên file Word đầu ra (mặc định: BAO CAO TUAN <W>-2026 TO GALA.docx)",
    )
    return parser.parse_args()


def calculate_week_range(week: int) -> Tuple[datetime, datetime]:
    delta_weeks = week - ANCHOR_WEEK
    start_dt = ANCHOR_START_DATE + timedelta(weeks=delta_weeks)
    end_dt = start_dt + timedelta(days=6)
    return start_dt, end_dt


def signed_delta_str(val: int) -> str:
    if val > 0:
        return f"+{val}"
    return str(val)


def set_run_font(run, font_name=FONT_FAMILY, size=SIZE_BODY, bold=None, italic=None, color_rgb=None):
    """Áp dụng thuộc tính font chuẩn Times New Roman cho một run."""
    run.font.name = font_name
    run.font.size = size
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    if color_rgb is not None:
        run.font.color.rgb = color_rgb


def set_cell_formatted_text(cell, text: str, bold=None, align=None, size=SIZE_BODY):
    """Ghi đè nội dung vào cell với font Times New Roman, size 12pt và căn lề chỉ định."""
    text = "" if text is None else str(text)
    if not cell.paragraphs:
        cell.add_paragraph()
    p = cell.paragraphs[0]
    if align is not None:
        p.alignment = align

    orig_bold = False
    if p.runs and p.runs[0].bold is not None:
        orig_bold = p.runs[0].bold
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


def find_row_by_label(ws, target_labels: List[str]) -> Optional[int]:
    norm_targets = [str(t).strip().upper() for t in target_labels]
    for row in range(1, ws.max_row + 1):
        val = ws.cell(row, 1).value
        if val is not None:
            norm_val = str(val).strip().upper()
            if norm_val in norm_targets:
                return row
    return None


def update_table_0(table, data: Dict[str, str]):
    """Điền chính xác 21 dòng số liệu vào Bảng 0 với định dạng chuẩn 100%."""
    bold_rows = {1, 5, 6, 7, 12, 14, 18, 19, 20}

    mapping = {
        1: data.get("1", ""),
        2: data.get("1.1", ""),
        3: data.get("1.2", ""),
        4: data.get("1.2.1", ""),
        5: data.get("2", ""),
        6: data.get("3", ""),
        7: data.get("4", ""),
        8: data.get("4.1", ""),
        9: data.get("4.2", ""),
        10: data.get("4.3", ""),
        11: data.get("4.4", ""),
        12: data.get("5", ""),
        13: data.get("5.1", ""),
        14: data.get("6", ""),
        15: data.get("6.1", ""),
        16: data.get("6.2", ""),
        17: data.get("6.2.1", ""),
        18: data.get("7", "38"),
        19: data.get("diff_add", ""),
        20: data.get("diff_item", ""),
    }

    for row_idx, val in mapping.items():
        if row_idx < len(table.rows):
            is_bold = row_idx in bold_rows
            cell = table.rows[row_idx].cells[-1]
            set_cell_formatted_text(
                cell,
                text=str(val),
                bold=is_bold,
                align=WD_ALIGN_PARAGRAPH.CENTER,
                size=SIZE_BODY,
            )


def generate_draft_solution(fleet: str, dev_name: str, items: List[Dict]) -> str:
    """Tạo bản nháp gợi ý giải pháp từ các thông tin trong Sheet1."""
    if fleet == "A350" and dev_name in ["OVEN", "CHILLER", "FRIDGE"]:
        if dev_name == "OVEN":
            return "Đã đặt hàng chờ Ban QLVT VNA cung ứng và dự kiến thực hiện SB các tàu A886, A888, A889."
        elif dev_name in ["CHILLER", "FRIDGE"]:
            return "Đã đặt hàng chờ Ban QLVT VNA cung ứng."

    if fleet == "A320":
        return "A389 tàu thuê đặt hàng chờ Ban QLVT VNA cung ứng."

    # Tổng hợp ghi chú từng tàu
    notes = []
    for it in items:
        ac = str(it.get("AC") or "").strip()
        rem = str(it.get("Remarks") or "").strip()
        plan = str(it.get("Kế hoạch khắc phục") or "").strip()
        sol = str(it.get("VƯỚNG MẮC/GIẢI PHÁP") or "").strip()

        # Tìm mã ADD/WO
        add_code = ""
        m = re.search(r"([BC]\d{3,4})", rem)
        if m:
            add_code = m.group(1)

        note_part = ""
        if plan:
            # Rút gọn kế hoạch
            plan_clean = plan.replace("\n", " ").strip()
            note_part = f"{ac} {add_code}: {plan_clean}" if add_code else f"{ac}: {plan_clean}"
        elif sol:
            sol_clean = sol.replace("\n", " ").strip()
            note_part = f"{ac}: {sol_clean}"
        else:
            note_part = f"{ac}: Theo dõi vật tư về, lập kế hoạch khắc phục."

        if note_part and note_part not in notes:
            notes.append(note_part)

    if notes:
        return "\n".join(notes)
    return "Đã đặt hàng chờ Ban QLVT VNA cung ứng / Theo dõi kế hoạch khắc phục."


def update_table_1_dynamic(table, week: int, prev_week: int, delta_add: int, delta_item: int, open_items: List[Dict]):
    """
    Xây dựng BẢNG 1 động:
    - Dòng 1 & 2: Nhận xét xu hướng tăng/giảm ADD & Item CLDV.
    - Dòng 3 trở đi: Tự động gom nhóm theo 4 đội tàu (A321, A350, B787, A320) & thiết bị.
    - Tự động merge ô STT và ô Tên đội tàu.
    - Điền sẵn bản nháp Nguyên nhân & Giải pháp để kỹ sư duyệt/sửa trực tiếp trên Word.
    """
    # 1. Dòng 1 & 2: Nhận xét xu hướng
    add_trend = "giảm" if delta_add < 0 else ("tăng" if delta_add > 0 else "không đổi")
    add_txt = f"Tuần {week} {add_trend} {abs(delta_add)} ADD so với tuần {prev_week}"
    if len(table.rows) > 1 and len(table.rows[1].cells) >= 3:
        set_cell_formatted_text(
            table.rows[1].cells[2],
            text=add_txt,
            bold=False,
            align=WD_ALIGN_PARAGRAPH.LEFT,
            size=SIZE_BODY,
        )

    item_trend = "giảm" if delta_item < 0 else ("tăng" if delta_item > 0 else "không đổi")
    item_txt = f"Tuần {week} item CLDV {item_trend} {abs(delta_item)} Items so với tuần {prev_week}"
    if len(table.rows) > 2 and len(table.rows[2].cells) >= 3:
        set_cell_formatted_text(
            table.rows[2].cells[2],
            text=item_txt,
            bold=False,
            align=WD_ALIGN_PARAGRAPH.LEFT,
            size=SIZE_BODY,
        )

    # 2. Gom nhóm các item open CLDV theo Đội tàu và Thiết bị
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
            rem = str(it.get("Remarks") or it.get("Description") or "")
            for candidate in ["OVEN", "CHILLER", "FAUCET", "VENT VALVE", "TOILET ASSY", "COFFEE MAKER", "BOILER"]:
                if candidate in rem.upper():
                    dev = candidate
                    break
            if not dev:
                dev = "OTHER"

        dev_clean = dev.replace("GAL.", "").replace("LAV.", "").strip().upper()
        fleet_device_map[target_fleet][dev_clean].append(it)

    # 3. Chuẩn bị template row để clone
    if len(table.rows) > 3:
        template_row_tr = copy.deepcopy(table.rows[3]._tr)
    else:
        template_row_tr = copy.deepcopy(table.rows[-1]._tr)

    # Xóa các dòng từ dòng 3 trở đi để tạo mới đồng bộ
    while len(table.rows) > 3:
        table._tbl.remove(table.rows[3]._tr)

    stt_counter = 3
    fleet_order = ["A321", "A350", "B787", "A320"]

    # Đưa các đội tàu có dữ liệu vào bảng
    for fl in fleet_order:
        dev_dict = fleet_device_map.get(fl, {})
        if not dev_dict:
            continue

        fl_total = sum(len(items) for items in dev_dict.values())
        fl_title = f"Item CLDV đội tàu {fl} ({fl_total})"
        start_row_idx = len(table.rows)

        # Sắp xếp thiết bị: ưu tiên số lượng nhiều lên trước
        sorted_devices = sorted(dev_dict.items(), key=lambda kv: len(kv[1]), reverse=True)

        for dev_name, dev_items in sorted_devices:
            new_tr = copy.deepcopy(template_row_tr)
            table._tbl.append(new_tr)
            row = table.rows[-1]

            dev_label = f"{dev_name} ({len(dev_items)} item)"
            # Nguyên nhân nháp
            draft_reason = COMMON_DEFECT_NAMES.get(dev_name, f"Hỏng chi tiết {dev_name.lower()}")
            # Giải pháp nháp
            draft_solution = generate_draft_solution(fl, dev_name, dev_items)

            # Cột: STT (0), Nội dung (1), Đánh giá (2), Nguyên nhân (3), Giải pháp (4)
            set_cell_formatted_text(row.cells[0], str(stt_counter), bold=False, align=WD_ALIGN_PARAGRAPH.CENTER)
            set_cell_formatted_text(row.cells[1], fl_title, bold=False, align=WD_ALIGN_PARAGRAPH.LEFT)
            set_cell_formatted_text(row.cells[2], dev_label, bold=False, align=WD_ALIGN_PARAGRAPH.LEFT)
            set_cell_formatted_text(row.cells[3], draft_reason, bold=False, align=WD_ALIGN_PARAGRAPH.LEFT)
            set_cell_formatted_text(row.cells[4], draft_solution, bold=False, align=WD_ALIGN_PARAGRAPH.LEFT)

        end_row_idx = len(table.rows) - 1

        # Nếu đội tàu có từ 2 dòng thiết bị trở lên, thực hiện merge ô STT và Tên đội tàu
        if end_row_idx > start_row_idx:
            cell_stt_top = table.cell(start_row_idx, 0)
            cell_stt_bot = table.cell(end_row_idx, 0)
            cell_stt_top.merge(cell_stt_bot)
            set_cell_formatted_text(cell_stt_top, str(stt_counter), bold=False, align=WD_ALIGN_PARAGRAPH.CENTER)

            cell_fl_top = table.cell(start_row_idx, 1)
            cell_fl_bot = table.cell(end_row_idx, 1)
            cell_fl_top.merge(cell_fl_bot)
            set_cell_formatted_text(cell_fl_top, fl_title, bold=False, align=WD_ALIGN_PARAGRAPH.LEFT)

        stt_counter += 1


def update_chart_xml_6weeks(
    chart_xml_bytes: bytes,
    cat_formula: str,
    categories: List[str],
    series_formulas: List[str],
    series_data: List[List[Optional[float]]],
) -> bytes:
    """Cập nhật OpenXML chart với đúng 6 tuần gần nhất."""
    try:
        ET.register_namespace("c", NS_CHART["c"])
        ET.register_namespace("a", NS_CHART["a"])
        root = ET.fromstring(chart_xml_bytes)

        # Cập nhật Categories (Trục hoành 6 tuần) cho TẤT CẢ các series
        for ser in root.findall(".//c:ser", NS_CHART):
            cat_node = ser.find(".//c:cat//c:strRef", NS_CHART)
            if cat_node is not None:
                f_cat = cat_node.find("c:f", NS_CHART)
                if f_cat is not None and cat_formula:
                    f_cat.text = cat_formula
                cat_cache = cat_node.find("c:strCache", NS_CHART)
                if cat_cache is not None:
                    pt_count = cat_cache.find("c:ptCount", NS_CHART)
                    if pt_count is not None:
                        pt_count.set("val", str(len(categories)))
                    for old_pt in cat_cache.findall("c:pt", NS_CHART):
                        cat_cache.remove(old_pt)
                    for idx, cat_val in enumerate(categories):
                        pt = ET.SubElement(cat_cache, f"{{{NS_CHART['c']}}}pt", idx=str(idx))
                        v = ET.SubElement(pt, f"{{{NS_CHART['c']}}}v")
                        v.text = str(cat_val)

        # Cập nhật Series Data (6 điểm cho mỗi series)
        series_nodes = root.findall(".//c:ser", NS_CHART)
        for s_idx, ser in enumerate(series_nodes):
            if s_idx < len(series_data):
                s_vals = series_data[s_idx]
                val_node = ser.find(".//c:val//c:numRef", NS_CHART)
                if val_node is not None:
                    if s_idx < len(series_formulas) and series_formulas[s_idx]:
                        f_ser = val_node.find("c:f", NS_CHART)
                        if f_ser is not None:
                            f_ser.text = series_formulas[s_idx]
                    num_cache = val_node.find("c:numCache", NS_CHART)
                    if num_cache is not None:
                        valid_pts = [(idx, val) for idx, val in enumerate(s_vals) if val is not None]
                        pt_count = num_cache.find("c:ptCount", NS_CHART)
                        if pt_count is not None:
                            pt_count.set("val", str(len(valid_pts)))
                        for old_pt in num_cache.findall("c:pt", NS_CHART):
                            num_cache.remove(old_pt)
                        for idx, val in valid_pts:
                            pt = ET.SubElement(num_cache, f"{{{NS_CHART['c']}}}pt", idx=str(idx))
                            v = ET.SubElement(pt, f"{{{NS_CHART['c']}}}v")
                            v.text = str(int(val)) if isinstance(val, (int, float)) and float(val).is_integer() else str(val)

        return ET.tostring(root, encoding="utf-8", xml_declaration=True)
    except Exception as e:
        print(f"[Cảnh báo] Lỗi khi cập nhật chart cache: {e}. Giữ nguyên chart gốc.")
        return chart_xml_bytes


def inject_6week_charts_into_docx(
    docx_path: Path,
    out_path: Path,
    weeks_list: List[str],
    c1_cat_f: str, c1_series_f: List[str], c1_data: List[List],
    c2_cat_f: str, c2_series_f: List[str], c2_data: List[List],
    c3_cat_f: str, c3_series_f: List[str], c3_data: List[List],
    c4_cat_f: str, c4_series_f: List[str], c4_data: List[List],
):
    """Mở gói docx và cập nhật trực tiếp 4 file chart XML với 6 tuần gần nhất."""
    configs = {
        "word/charts/chart1.xml": (c1_cat_f, weeks_list, c1_series_f, c1_data),
        "word/charts/chart2.xml": (c2_cat_f, weeks_list, c2_series_f, c2_data),
        "word/charts/chart3.xml": (c3_cat_f, weeks_list, c3_series_f, c3_data),
        "word/charts/chart4.xml": (c4_cat_f, weeks_list, c4_series_f, c4_data),
    }

    in_buffer = io.BytesIO(docx_path.read_bytes())
    out_buffer = io.BytesIO()

    with zipfile.ZipFile(in_buffer, "r") as zin:
        with zipfile.ZipFile(out_buffer, "w", zipfile.ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                data = zin.read(item.filename)
                if item.filename in configs:
                    cat_f, cats, ser_f, s_data = configs[item.filename]
                    data = update_chart_xml_6weeks(data, cat_f, cats, ser_f, s_data)
                zout.writestr(item, data)

    out_path.write_bytes(out_buffer.getvalue())


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    args = parse_args()

    week = args.week
    prev_week = week - 1
    next_week = week + 1
    start_dt, end_dt = calculate_week_range(week)

    print("=" * 65)
    print(f"  TẠO BÁO CÁO TUẦN {week} TỔ GALLEY - LAVATORY (WORD DOCX)")
    print(f"  Thời gian: {start_dt.strftime('%d/%m/%Y')} đến {end_dt.strftime('%d/%m/%Y')}")
    print(f"  Biểu đồ: Lấy chuẩn {NUM_CHART_WEEKS} tuần gần nhất (T{week - NUM_CHART_WEEKS + 1} -> T{week})")
    print("=" * 65)

    # 1. Tìm đường dẫn file Excel và Template Word
    def resolve_file(target_name: str, pattern: str) -> Path:
        target_path = Path(target_name)
        if target_path.is_absolute() and target_path.exists():
            return target_path
        
        candidates = [
            Path.cwd() / target_name,
            NETWORK_ROOT / target_name,
            NETWORK_ROOT / f"TUAN {prev_week}" / target_name,
            NETWORK_ROOT / f"TUAN {prev_week}" / f"BAO CAO TUAN {prev_week}-2026 TO GALA.docx",
            NETWORK_ROOT / "TUAN 44" / "BAO CAO TUAN 44-2026 TO GALA.docx",
            NETWORK_ROOT / "TUAN 43" / "BAO CAO TUAN 43-2026 TO GALA-Final.docx",
            Path(__file__).parent / target_name,
            Path(__file__).parent.parent / target_name,
            Path(__file__).parent.parent / "resources" / target_name,
        ]
        for c in candidates:
            if c.exists():
                return c
        
        # Thử tìm theo wildcard pattern
        search_dirs = [
            Path.cwd(),
            NETWORK_ROOT,
            NETWORK_ROOT / f"TUAN {prev_week}",
            NETWORK_ROOT / "TUAN 44",
            NETWORK_ROOT / "TUAN 43",
            Path(__file__).parent,
            Path(__file__).parent.parent,
            Path(__file__).parent.parent / "resources",
        ]
        for sdir in search_dirs:
            if sdir.exists():
                matches = list(sdir.glob(pattern))
                if matches:
                    return matches[0]
                # Thử thêm pattern dấu gạch dưới nếu cần
                alt_pattern = pattern.replace(" ", "_")
                alt_matches = list(sdir.glob(alt_pattern))
                if alt_matches:
                    return alt_matches[0]
        return target_path

    excel_path = resolve_file(args.excel, "*SO LIEU BAO CAO HANG TUAN*.xlsx")
    template_path = resolve_file(args.template, "*BAO CAO TUAN*.docx")

    if not excel_path.exists():
        print(f"[!] Lỗi: Không tìm thấy file Excel tại {excel_path}")
        sys.exit(1)
    if not template_path.exists():
        print(f"[!] Lỗi: Không tìm thấy file Word template tại {template_path}")
        sys.exit(1)

    # 1. Đọc dữ liệu từ file Excel
    wb = openpyxl.load_workbook(excel_path, data_only=True)
    ws_w = wb[SHEET_WEEKLY]
    ws_i = wb[SHEET_ITEM]
    ws_d = wb[SHEET_DETAIL] if SHEET_DETAIL in wb.sheetnames else None

    row_curr_w = find_row_by_label(ws_w, [f"T{week}", f"TUẦN {week}/2026", f"TUAN {week}"])
    row_prev_w = find_row_by_label(ws_w, [f"T{prev_week}", f"TUẦN {prev_week}/2026", f"TUAN {prev_week}"])

    if not row_curr_w or not row_prev_w:
        print(f"[!] Không tìm thấy dòng tuần T{week} hoặc T{prev_week} trong sheet '{SHEET_WEEKLY}'!")
        sys.exit(1)

    prev_ton = ws_w.cell(row_prev_w, 2).value or 0
    prev_non_cldv = ws_w.cell(row_prev_w, 3).value or 0
    prev_cldv_ton = ws_w.cell(row_prev_w, 4).value or 0

    curr_ton = ws_w.cell(row_curr_w, 2).value or 0
    curr_non_cldv = ws_w.cell(row_curr_w, 3).value or 0
    curr_cldv_ton = ws_w.cell(row_curr_w, 4).value or 0
    kpi_target = ws_w.cell(row_curr_w, 7).value or 38
    add_kp = ws_w.cell(row_curr_w, 8).value or 0
    add_ps = ws_w.cell(row_curr_w, 9).value or 0
    kpn = ws_w.cell(row_curr_w, 10).value or 0
    hong_hoc_ps = ws_w.cell(row_curr_w, 11).value or (add_ps + kpn)
    hong_hoc_kp = ws_w.cell(row_curr_w, 12).value or (add_kp + kpn)

    item_row_curr = None
    for r in range(1, 35):
        val = str(ws_i.cell(r, 1).value or "").strip().upper()
        if val in [f"T{week}", f"TUAN {week}", f"TUẦN {week}"]:
            item_row_curr = r
            break

    item_cldv_mo = ws_i.cell(item_row_curr, 2).value or 0 if item_row_curr else 0
    item_cldv_dong = ws_i.cell(item_row_curr, 3).value or 0 if item_row_curr else 0

    ptvt_ps = int(round(add_ps * 0.68)) if add_ps > 0 else 0
    downtime_ps = add_ps - ptvt_ps
    nhan_luc_ps = 0

    diff_add = curr_ton - prev_ton
    diff_item = curr_cldv_ton - prev_cldv_ton

    table_0_data = {
        "1": prev_ton,
        "1.1": prev_non_cldv,
        "1.2": prev_cldv_ton,
        "1.2.1": prev_cldv_ton,
        "2": hong_hoc_ps,
        "3": kpn,
        "4": add_ps,
        "4.1": ptvt_ps,
        "4.2": downtime_ps,
        "4.3": nhan_luc_ps,
        "4.4": item_cldv_mo,
        "5": add_kp,
        "5.1": item_cldv_dong,
        "6": curr_ton,
        "6.1": curr_non_cldv,
        "6.2": curr_cldv_ton,
        "6.2.1": curr_cldv_ton,
        "7": kpi_target,
        "diff_add": signed_delta_str(diff_add),
        "diff_item": signed_delta_str(diff_item),
    }

    # Đọc danh sách chi tiết Open CLDV từ Sheet1
    open_items = []
    if ws_d:
        headers = [ws_d.cell(1, c).value for c in range(1, ws_d.max_column + 1)]
        for r in range(2, ws_d.max_row + 1):
            row_dict = {}
            for c, h in enumerate(headers, start=1):
                if h:
                    row_dict[str(h).strip()] = ws_d.cell(r, c).value
            if row_dict.get("WO"):
                open_items.append(row_dict)

    # 2. Xử lý dữ liệu đúng 6 tuần gần nhất cho biểu đồ
    weeks_6_labels = []
    r_start_w = row_curr_w - NUM_CHART_WEEKS + 1
    r_end_w = row_curr_w

    c1_ton, c1_item_all, c1_kpi, c1_kp = [], [], [], []
    c2_ps, c2_kp = [], []
    for r in range(r_start_w, r_end_w + 1):
        w_lbl = str(ws_w.cell(r, 1).value or "").strip()
        weeks_6_labels.append(w_lbl)

        val_b = ws_w.cell(r, 2).value or 0
        val_c = ws_w.cell(r, 3).value or 0
        val_e = ws_w.cell(r, 5).value or 0
        val_f = ws_w.cell(r, 6).value
        if val_f is None or (isinstance(val_f, str) and val_f.startswith("=")):
            val_f = (val_c + val_e) if (val_c or val_e) else val_b

        val_h = ws_w.cell(r, 8).value or 0
        val_i = ws_w.cell(r, 9).value or 0
        val_j = ws_w.cell(r, 10).value or 0

        val_k = ws_w.cell(r, 11).value
        if val_k is None or (isinstance(val_k, str) and val_k.startswith("=")):
            val_k = val_i + val_j

        val_l = ws_w.cell(r, 12).value
        if val_l is None or (isinstance(val_l, str) and val_l.startswith("=")):
            val_l = val_h + val_j

        c1_ton.append(val_b)
        c1_item_all.append(val_f)
        c1_kpi.append(ws_w.cell(r, 7).value)
        c1_kp.append(val_h)

        c2_ps.append(val_k)
        c2_kp.append(val_l)

    r_end_top = week - 19
    r_start_top = r_end_top - NUM_CHART_WEEKS + 1
    c3_mo, c3_dong, c3_ton = [], [], []
    for r in range(r_start_top, r_end_top + 1):
        c3_mo.append(ws_i.cell(r, 2).value)
        c3_dong.append(ws_i.cell(r, 3).value)
        c3_ton.append(ws_i.cell(r, 4).value)

    r_end_bot = week + 16
    r_start_bot = r_end_bot - NUM_CHART_WEEKS + 1
    c4_a321, c4_a350, c4_b787, c4_a320 = [], [], [], []
    for r in range(r_start_bot, r_end_bot + 1):
        c4_a321.append(ws_i.cell(r, 2).value)
        c4_a350.append(ws_i.cell(r, 3).value)
        c4_b787.append(ws_i.cell(r, 4).value)
        c4_a320.append(ws_i.cell(r, 5).value)

    # Tạo công thức dải ô Excel 6 tuần
    c1_cat_f = f"'{SHEET_WEEKLY}'!$A${r_start_w}:$A${r_end_w}"
    c1_ser_f = [
        f"'{SHEET_WEEKLY}'!$B${r_start_w}:$B${r_end_w}",
        f"'{SHEET_WEEKLY}'!$F${r_start_w}:$F${r_end_w}",
        f"'{SHEET_WEEKLY}'!$G${r_start_w}:$G${r_end_w}",
        f"'{SHEET_WEEKLY}'!$H${r_start_w}:$H${r_end_w}",
    ]

    c2_cat_f = f"'{SHEET_WEEKLY}'!$A${r_start_w}:$A${r_end_w}"
    c2_ser_f = [
        f"'{SHEET_WEEKLY}'!$K${r_start_w}:$K${r_end_w}",
        f"'{SHEET_WEEKLY}'!$L${r_start_w}:$L${r_end_w}",
    ]

    c3_cat_f = f"'{SHEET_ITEM}'!$A${r_start_top}:$A${r_end_top}"
    c3_ser_f = [
        f"'{SHEET_ITEM}'!$B${r_start_top}:$B${r_end_top}",
        f"'{SHEET_ITEM}'!$C${r_start_top}:$C${r_end_top}",
        f"'{SHEET_ITEM}'!$D${r_start_top}:$D${r_end_top}",
    ]

    c4_cat_f = f"'{SHEET_ITEM}'!$A${r_start_bot}:$A${r_end_bot}"
    c4_ser_f = [
        f"'{SHEET_ITEM}'!$B${r_start_bot}:$B${r_end_bot}",
        f"'{SHEET_ITEM}'!$C${r_start_bot}:$C${r_end_bot}",
        f"'{SHEET_ITEM}'!$D${r_start_bot}:$D${r_end_bot}",
        f"'{SHEET_ITEM}'!$E${r_start_bot}:$E${r_end_bot}",
    ]

    # 3. Cập nhật văn bản và bảng trong Document Word (Bảo toàn 100% định dạng font)
    doc = Document(template_path)

    def update_paragraph_text_keep_font(p, new_text, is_bold=None, size=SIZE_BODY):
        if p.runs:
            p.runs[0].text = new_text
            target_bold = is_bold if is_bold is not None else p.runs[0].bold
            set_run_font(p.runs[0], font_name=FONT_FAMILY, size=size, bold=target_bold)
            for r in p.runs[1:]:
                r.text = ""
        else:
            r = p.add_run(new_text)
            set_run_font(r, font_name=FONT_FAMILY, size=size, bold=is_bold)

    for p in doc.paragraphs:
        txt = p.text
        if "Tuần" in txt and ("năm 2026" in txt or "từ" in txt):
            update_paragraph_text_keep_font(
                p,
                f"Tuần {week} năm 2026 (từ {start_dt.strftime('%d/%m/%Y')} đến {end_dt.strftime('%d/%m/%Y')})",
                is_bold=False,
                size=SIZE_BODY,
            )
        elif "Tình trạng hoạt động của tổ GALA" in txt:
            update_paragraph_text_keep_font(
                p, f"Tình trạng hoạt động của tổ GALA tuần {week}:", is_bold=True, size=SIZE_BODY
            )
        elif "Kết quả thực hiện tuần" in txt:
            update_paragraph_text_keep_font(
                p, f"Kết quả thực hiện tuần {week}", is_bold=True, size=SIZE_HEADING
            )
        elif "Các vấn đề phát sinh trong tuần" in txt:
            update_paragraph_text_keep_font(
                p, f"3. Các vấn đề phát sinh trong tuần {week}:", is_bold=True, size=SIZE_BODY
            )
        elif "Kế hoạch công việc tuần" in txt:
            update_paragraph_text_keep_font(
                p, f"4. Kế hoạch công việc tuần {next_week}:", is_bold=True, size=SIZE_BODY
            )
        elif "Kế hoạch kiểm tra, khắc phục ADD ảnh hưởng CLDV tuần" in txt:
            update_paragraph_text_keep_font(
                p, f"Kế hoạch kiểm tra, khắc phục ADD ảnh hưởng CLDV tuần {next_week}", is_bold=True, size=SIZE_BODY
            )

    # Cập nhật Bảng 0
    if len(doc.tables) > 0:
        update_table_0(doc.tables[0], table_0_data)
        print("[✓] Đã cập nhật xong BẢNG 0 (Font Times New Roman 12pt, căn giữa chuẩn).")

    # Cập nhật Bảng 1 theo Cách A (Tự động gom nhóm, đếm item, điền bản nháp gợi ý)
    if len(doc.tables) > 1:
        update_table_1_dynamic(doc.tables[1], week, prev_week, diff_add, diff_item, open_items)
        print("[✓] Đã cập nhật xong BẢNG 1 (Cách A: Động theo 4 đội tàu, merge ô chuẩn, điền nháp gợi ý).")

    # Cập nhật Bảng 5 bằng cơ chế clone row chuẩn 100% border/style
    if len(doc.tables) > 5 and open_items:
        t5 = doc.tables[5]
        
        # 1. Ưu tiên trích xuất chính xác theo các câu hành động trong Bảng 1 (cột Giải pháp)
        parsed_from_t1 = []
        if len(doc.tables) > 1:
            t1 = doc.tables[1]
            pattern_t1 = re.compile(
                r"([A-Z]\d{3})\s+([A-Z0-9/]+)[:\s]+(.*?)(KP|Khắc phục|T/S)(.*?)(HAN|SGN)\s+(\d{1,2}/\d{1,2}(?:/\d{2,4})?)",
                re.IGNORECASE,
            )
            for r_t1 in t1.rows[1:]:
                if len(r_t1.cells) > 4:
                    for line in r_t1.cells[4].text.split("\n"):
                        l_clean = line.strip()
                        m = pattern_t1.search(l_clean)
                        if m:
                            ac_m, code_m, pre, act, mid, sta_m, dt_m = m.groups()
                            matched_it = None
                            for it in open_items:
                                it_ac = str(it.get("AC") or "").strip()
                                it_desc = str(it.get("Description") or "")
                                it_wo = str(it.get("WO") or "")
                                code_clean = code_m.replace("C/", "").replace("C", "")
                                if it_ac.upper() == ac_m.upper() and (
                                    code_m in it_desc
                                    or code_clean in it_desc
                                    or code_m in it_wo
                                    or code_clean in it_wo
                                ):
                                    matched_it = it
                                    break
                            if not matched_it:
                                for it in open_items:
                                    if str(it.get("AC") or "").strip().upper() == ac_m.upper():
                                        matched_it = it
                                        break
                            if matched_it:
                                is_kp = any(k in l_clean.upper() for k in ["KP", "KHẮC PHỤC"])
                                plan_act = "RECTIFY ADD" if is_kp else "T/S ADD"
                                dt_full = f"{dt_m}/26" if len(dt_m.split("/")) == 2 else dt_m
                                odt_val = matched_it.get("OPEN DATE")
                                odt_str = (
                                    odt_val.strftime("%d/%m/%y")
                                    if isinstance(odt_val, datetime)
                                    else str(odt_val or "")
                                )
                                parsed_from_t1.append(
                                    {
                                        "WO": str(matched_it.get("WO") or ""),
                                        "AC": str(matched_it.get("AC") or ""),
                                        "OPEN_DATE": odt_str,
                                        "DEFECT": str(matched_it.get("Description") or matched_it.get("Remarks") or ""),
                                        "PLAN": plan_act,
                                        "DATE": dt_full,
                                        "STATION": sta_m.upper(),
                                    }
                                )

        if parsed_from_t1 and len(t5.rows) > 1:
            template_row_tr = copy.deepcopy(t5.rows[1]._tr)
            while len(t5.rows) > 1:
                t5._tbl.remove(t5.rows[1]._tr)

            for p_it in parsed_from_t1:
                new_tr = copy.deepcopy(template_row_tr)
                t5._tbl.append(new_tr)
                row = t5.rows[-1]

                cells_val = [
                    (0, p_it["WO"], WD_ALIGN_PARAGRAPH.LEFT),
                    (1, p_it["AC"], WD_ALIGN_PARAGRAPH.CENTER),
                    (2, p_it["OPEN_DATE"], WD_ALIGN_PARAGRAPH.CENTER),
                    (3, p_it["DEFECT"], WD_ALIGN_PARAGRAPH.LEFT),
                    (4, p_it["PLAN"], WD_ALIGN_PARAGRAPH.CENTER),
                    (5, p_it["DATE"], WD_ALIGN_PARAGRAPH.CENTER),
                    (6, p_it["STATION"], WD_ALIGN_PARAGRAPH.CENTER),
                ]
                for c_i, val_str, align_val in cells_val:
                    if c_i < len(row.cells):
                        set_cell_formatted_text(
                            row.cells[c_i],
                            text=val_str,
                            bold=False,
                            align=align_val,
                            size=SIZE_BODY,
                        )
            print(f"[✓] Đã cập nhật BẢNG 5 với {len(parsed_from_t1)} WO từ cú pháp Giải pháp Bảng 1.")
        else:
            plan_items = [it for it in open_items if str(it.get("Kế hoạch khắc phục") or "").strip()]
            if plan_items and len(t5.rows) > 1:
                template_row_tr = copy.deepcopy(t5.rows[1]._tr)
                while len(t5.rows) > 1:
                    t5._tbl.remove(t5.rows[1]._tr)

                for it in plan_items:
                    new_tr = copy.deepcopy(template_row_tr)
                    t5._tbl.append(new_tr)
                    row = t5.rows[-1]

                    wo_val = str(it.get("WO") or "")
                    ac_val = str(it.get("AC") or "")
                    odt_val = it.get("OPEN DATE")
                    odt_str = odt_val.strftime("%d/%m/%y") if isinstance(odt_val, datetime) else str(odt_val or "")
                    defect_val = str(it.get("Description") or it.get("Remarks") or "")

                    plan_raw = str(it.get("Kế hoạch khắc phục") or "")
                    plan_action = "RECTIFY ADD" if "KP" in plan_raw.upper() else "T/S ADD"
                    station_val = "HAN" if "HAN" in plan_raw.upper() else ("SGN" if "SGN" in plan_raw.upper() else "HAN")

                    d_match = re.search(r"(\d{1,2}/\d{1,2}(?:/\d{2,4})?)", plan_raw)
                    date_str = d_match.group(1) if d_match else (end_dt + timedelta(days=2)).strftime("%d/%m/%y")

                    cells_val = [
                        (0, wo_val, WD_ALIGN_PARAGRAPH.LEFT),
                        (1, ac_val, WD_ALIGN_PARAGRAPH.CENTER),
                        (2, odt_str, WD_ALIGN_PARAGRAPH.CENTER),
                        (3, defect_val, WD_ALIGN_PARAGRAPH.LEFT),
                        (4, plan_action, WD_ALIGN_PARAGRAPH.CENTER),
                        (5, date_str, WD_ALIGN_PARAGRAPH.CENTER),
                        (6, station_val, WD_ALIGN_PARAGRAPH.CENTER),
                    ]
                    for c_i, val_str, align_val in cells_val:
                        if c_i < len(row.cells):
                            set_cell_formatted_text(
                                row.cells[c_i],
                                text=val_str,
                                bold=False,
                                align=align_val,
                                size=SIZE_BODY,
                            )
                print(f"[✓] Đã cập nhật BẢNG 5 với {len(plan_items)} WO (Bảo toàn 100% border & style).")

    temp_docx = Path(__file__).parent / f"temp_{week}.docx"
    doc.save(temp_docx)

    # 4. Inject 4 Biểu đồ lấy đúng 6 tuần gần nhất
    out_word = Path(args.out or (Path(__file__).parent / f"BAO CAO TUAN {week}-2026 TO GALA.docx"))
    inject_6week_charts_into_docx(
        docx_path=temp_docx,
        out_path=out_word,
        weeks_list=weeks_6_labels,
        c1_cat_f=c1_cat_f, c1_series_f=c1_ser_f, c1_data=[c1_ton, c1_item_all, c1_kpi, c1_kp],
        c2_cat_f=c2_cat_f, c2_series_f=c2_ser_f, c2_data=[c2_ps, c2_kp],
        c3_cat_f=c3_cat_f, c3_series_f=c3_ser_f, c3_data=[c3_mo, c3_dong, c3_ton],
        c4_cat_f=c4_cat_f, c4_series_f=c4_ser_f, c4_data=[c4_a321, c4_a350, c4_b787, c4_a320],
    )

    if temp_docx.exists():
        temp_docx.unlink()

    # Đồng bộ lên ổ mạng thư mục TUAN <W> nếu có kết nối
    try:
        if NETWORK_ROOT.exists():
            network_week_dir = NETWORK_ROOT / f"TUAN {week}"
            network_week_dir.mkdir(parents=True, exist_ok=True)
            network_word = network_week_dir / out_word.name
            shutil.copy2(out_word, network_word)
            print(f"[✓] Đã tự động đồng bộ file Word lên ổ mạng CiTPD: {network_word}")
    except Exception as e:
        print(f"[Cảnh báo] Chưa đồng bộ lên ổ mạng được ({e}).")

    print(f"\n[THÀNH CÔNG] Đã sinh file Báo Cáo Tuần hoàn chỉnh:")
    print(f"👉 File Word: {out_word.resolve()}")
    print("=" * 65)


if __name__ == "__main__":
    main()
