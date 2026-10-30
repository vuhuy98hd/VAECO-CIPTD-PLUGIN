#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Module 2: Sinh file PowerPoint Báo Cáo Tháng Tổ Galley - Lavatory (CiTPD)
Cập nhật 8 slide chuẩn từ template: Bảng tổng hợp S2-S3, 4 biểu đồ S4,
Bảng đánh giá S5 từ báo cáo tuần chốt, và kế hoạch S6-S8.
"""

import os
import sys
import glob
import json
import calendar
import argparse
import docx
import pptx
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls

# Đảm bảo in tiếng Việt chuẩn trên Windows console
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

DEFAULT_NETWORK_REPORT_DIR = r"\\10.4.4.14\Chi nhanh BD Noi that\CN Noi That\04. Engineering - Planning Div\17. TO GALLEY LAVATORY\02. BAO CAO\02. BAO CAO THANG\2026"
DEFAULT_NETWORK_WEEKLY_DIR = r"\\10.4.4.14\Chi nhanh BD Noi that\CN Noi That\04. Engineering - Planning Div\17. TO GALLEY LAVATORY\02. BAO CAO\01. BAO CAO TUAN\2026"


def find_weekly_docx(weekly_dir, end_week):
    """Tìm file Word báo cáo tuần chốt (vd: TUAN 44/BAO CAO TUAN 44*.docx hoặc trực tiếp BAO CAO TUAN 44*.docx)."""
    if not os.path.exists(weekly_dir):
        return None

    # 1. Tìm trong subfolder TUAN <end_week>
    tuan_dir = os.path.join(weekly_dir, f"TUAN {end_week}")
    if not os.path.isdir(tuan_dir):
        for d in os.listdir(weekly_dir):
            candidate = os.path.join(weekly_dir, d)
            if (f"TUAN {end_week}" in d.upper() or f"TUAN_{end_week}" in d.upper() or f"TUAN{end_week}" in d.upper()) and os.path.isdir(candidate):
                tuan_dir = candidate
                break

    if os.path.isdir(tuan_dir):
        docx_files = glob.glob(os.path.join(tuan_dir, "*.docx"))
        valid_files = [f for f in docx_files if not os.path.basename(f).startswith("~$")]
        if valid_files:
            valid_files.sort(key=lambda x: ("FINAL" in x.upper(), os.path.getmtime(x)), reverse=True)
            return valid_files[0]

    # 2. Tìm trực tiếp trong weekly_dir nếu có file BAO CAO TUAN <end_week>*.docx
    direct_files = glob.glob(os.path.join(weekly_dir, f"*TUAN*{end_week}*.docx"))
    valid_direct = [f for f in direct_files if not os.path.basename(f).startswith("~$")]
    if valid_direct:
        valid_direct.sort(key=lambda x: ("FINAL" in x.upper(), os.path.getmtime(x)), reverse=True)
        return valid_direct[0]

    return None


def update_chart_xml_cache(chart, new_cat, series_vals):
    """Cập nhật bộ nhớ đệm XML của biểu đồ để hiển thị ngay điểm dữ liệu mới."""
    try:
        cs = chart._chartSpace
        plot_areas = cs.xpath('.//*[local-name()="plotArea"]')
        if not plot_areas:
            return
        series_nodes = plot_areas[0].xpath('.//*[local-name()="ser"]')

        for idx, ser in enumerate(series_nodes):
            if idx >= len(series_vals):
                break
            val_to_add = series_vals[idx]
            if val_to_add is None:
                continue

            # 1. Thêm Category vào c:cat
            cat_caches = ser.xpath('.//*[local-name()="cat"]//*[local-name()="strCache"]')
            if cat_caches:
                c_cache = cat_caches[0]
                pt_counts = c_cache.xpath('./*[local-name()="ptCount"]')
                if pt_counts:
                    old_c = int(pt_counts[0].get('val'))
                    new_pt = parse_xml(f'<c:pt {nsdecls("c")} idx="{old_c}"><c:v>{new_cat}</c:v></c:pt>')
                    c_cache.append(new_pt)
                    pt_counts[0].set('val', str(old_c + 1))

            # 2. Thêm Value vào c:val
            val_caches = ser.xpath('.//*[local-name()="val"]//*[local-name()="numCache"]')
            if val_caches:
                v_cache = val_caches[0]
                pt_counts = v_cache.xpath('./*[local-name()="ptCount"]')
                if pt_counts:
                    old_c = int(pt_counts[0].get('val'))
                    new_pt = parse_xml(f'<c:pt {nsdecls("c")} idx="{old_c}"><c:v>{val_to_add}</c:v></c:pt>')
                    v_cache.append(new_pt)
                    pt_counts[0].set('val', str(old_c + 1))
    except Exception as e:
        print(f"Lưu ý khi cập nhật cache biểu đồ: {e}")


def adjust_pptx_table_rows(pptx_table, target_row_count):
    """Điều chỉnh số dòng của bảng PowerPoint bằng cách nhân bản hoặc xóa dòng."""
    import copy
    while len(pptx_table.rows) < target_row_count:
        tr = pptx_table._tbl.tr_lst[-1]
        pptx_table._tbl.append(copy.deepcopy(tr))
    while len(pptx_table.rows) > target_row_count:
        tr = pptx_table._tbl.tr_lst[-1]
        pptx_table._tbl.remove(tr)


def apply_tnr_to_presentation(prs):
    """Đảm bảo 100% văn bản trong presentation đều sử dụng font Times New Roman."""
    ns = 'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"'
    for slide in prs.slides:
        for shape in slide.shapes:
            if shape.has_text_frame:
                for p in shape.text_frame.paragraphs:
                    p.font.name = "Times New Roman"
                    for r in p.runs:
                        r.font.name = "Times New Roman"
                        rPr = r._r.get_or_add_rPr()
                        for tag in ["latin", "ea", "cs"]:
                            node = rPr.find(f"{{http://schemas.openxmlformats.org/drawingml/2006/main}}{tag}")
                            if node is None:
                                rPr.append(parse_xml(f'<a:{tag} {ns} typeface="Times New Roman"/>'))
                            else:
                                node.set("typeface", "Times New Roman")
            elif shape.has_table:
                for row in shape.table.rows:
                    for cell in row.cells:
                        for p in cell.text_frame.paragraphs:
                            p.font.name = "Times New Roman"
                            for r in p.runs:
                                r.font.name = "Times New Roman"
                                rPr = r._r.get_or_add_rPr()
                                for tag in ["latin", "ea", "cs"]:
                                    node = rPr.find(f"{{http://schemas.openxmlformats.org/drawingml/2006/main}}{tag}")
                                    if node is None:
                                        rPr.append(parse_xml(f'<a:{tag} {ns} typeface="Times New Roman"/>'))
                                    else:
                                        node.set("typeface", "Times New Roman")
            elif shape.has_chart:
                chart = shape.chart
                if chart.has_title and chart.chart_title.has_text_frame:
                    for p in chart.chart_title.text_frame.paragraphs:
                        p.font.name = "Times New Roman"
                        for r in p.runs:
                            r.font.name = "Times New Roman"


def copy_docx_table_to_pptx(docx_table, pptx_table, font_size_pt=None):
    """Sao chép nội dung text từ bảng Word sang bảng PowerPoint."""
    adjust_pptx_table_rows(pptx_table, len(docx_table.rows))
    min_cols = min(len(docx_table.columns), len(pptx_table.columns))

    for r_idx in range(len(docx_table.rows)):
        for c_idx in range(min_cols):
            cell_txt = docx_table.rows[r_idx].cells[c_idx].text.strip()
            # Giữ nguyên cấu trúc, không làm mất format ô
            p_cell = pptx_table.cell(r_idx, c_idx)
            p_cell.text = cell_txt
            if font_size_pt:
                for p in p_cell.text_frame.paragraphs:
                    p.font.size = pptx.util.Pt(font_size_pt)


def generate_monthly_report(month, start_week, end_week, year=2026, summary_data=None, summary_json=None, template_pptx=None, output_pptx=None, weekly_docx_path=None):
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    # 1. Lấy summary data
    if summary_data is None:
        if summary_json and os.path.exists(summary_json):
            with open(summary_json, "r", encoding="utf-8") as f:
                summary_data = json.load(f)
        else:
            from sync_monthly_data import sync_monthly
            summary_data = sync_monthly(month, start_week, end_week, year=year)

    # 2. Xác định template PPTX
    if not template_pptx:
        # Tìm template tháng trước trên mạng
        prev_month_dir = os.path.join(DEFAULT_NETWORK_REPORT_DIR, f"THANG {month - 1}")
        prev_pptx = os.path.join(prev_month_dir, f"BAO CAO THANG {month - 1} {year} - GALA.pptx")
        if os.path.exists(prev_pptx):
            template_pptx = prev_pptx
        else:
            template_pptx = os.path.join(base_dir, "resources", "BAO_CAO_THANG_MAU.pptx")

    if not os.path.exists(template_pptx):
        # Fallback local
        template_pptx = os.path.join(base_dir, f"BAO CAO THANG 9 2026 - GALA.pptx")

    # 3. Xác định output PPTX
    if not output_pptx:
        target_dir = os.path.join(DEFAULT_NETWORK_REPORT_DIR, f"THANG {month}")
        if not os.path.exists(DEFAULT_NETWORK_REPORT_DIR):
            target_dir = os.path.join(base_dir, f"THANG {month}")
        os.makedirs(target_dir, exist_ok=True)
        output_pptx = os.path.join(target_dir, f"BAO CAO THANG {month} {year} - GALA.pptx")

    print(f"=== BẮT ĐẦU TẠO BÁO CÁO THÁNG {month}/{year} ===")
    print(f"Template nguồn : {template_pptx}")
    print(f"File xuất ra   : {output_pptx}")

    prs = pptx.Presentation(template_pptx)
    last_day = calendar.monthrange(year, month)[1]
    date_str = f"{last_day:02d}/{month:02d}/{year}"

    # --- SLIDE 1: Bìa báo cáo ---
    slide1 = prs.slides[0]
    for shape in slide1.shapes:
        if shape.has_text_frame:
            txt = shape.text_frame.text
            if "BÁO CÁO THÁNG" in txt.upper():
                shape.text_frame.text = f"BÁO CÁO THÁNG {month:02d}/{year}   TỔ QUẢN LÝ HỎNG HÓC GALLEY - LAVATORY"
            elif "NỘI BÀI" in txt.upper() or "NOI BAI" in txt.upper():
                shape.text_frame.text = f"Nội bài, {date_str}"

    # --- SLIDE 2: Bảng tổng hợp hỏng hóc (Phần 1) ---
    slide2 = prs.slides[1]
    for shape in slide2.shapes:
        if shape.has_text_frame and "TỔNG HỢP HỎNG HÓC" in shape.text_frame.text.upper():
            shape.text_frame.text = f"TỔNG HỢP HỎNG HÓC CẬP NHẬT {date_str}"
        elif shape.has_table:
            t = shape.table
            s2 = summary_data["s2"]
            # Cập nhật cột 2 (index 2)
            mapping_s2 = [
                (1, s2["add_ton_dau"]),
                (2, s2["add_khong_cldv_dau"]),
                (3, s2["add_cldv_dau"]),
                (4, s2["item_cldv_dau"]),
                (5, s2["hh_ps_trong_thang"]),
                (6, s2["kpn_trong_thang"]),
                (7, s2["add_ps_trong_thang"]),
                (8, s2["ptvt"]),
                (9, s2["downtime"]),
                (10, s2["nhan_luc"]),
                (11, s2["item_cldv_mo"]),
                (12, s2["add_kp_trong_thang"])
            ]
            for row_idx, val in mapping_s2:
                if row_idx < len(t.rows):
                    t.cell(row_idx, 2).text = str(val)

    # --- SLIDE 3: Bảng tổng hợp hỏng hóc (Phần 2) ---
    slide3 = prs.slides[2]
    for shape in slide3.shapes:
        if shape.has_text_frame and "TỔNG HỢP HỎNG HÓC" in shape.text_frame.text.upper():
            shape.text_frame.text = f"TỔNG HỢP HỎNG HÓC CẬP NHẬT {date_str}"
        elif shape.has_table:
            t = shape.table
            s3 = summary_data["s3"]
            mapping_s3 = [
                (1, 2, s3["item_cldv_dong"]),
                (2, 2, s3["add_ton_cuoi"]),
                (3, 2, s3["add_khong_cldv_cuoi"]),
                (4, 2, s3["add_cldv_cuoi"]),
                (5, 2, s3["item_cldv_cuoi"]),
                (6, 2, s3["tong_cldv_khong_cldv"]),
                (7, 2, s3["kpi_target"]),
                (8, 2, s3["diff_add"]),
                (9, 2, s3["diff_item"]),
                (10, 2, s3["status_kpi"])
            ]
            # Cập nhật tiêu đề dòng KPI (dòng 7)
            if len(t.rows) > 7:
                t.cell(7, 1).text = f"KPI mục tiêu tháng {month}/{year}"
            for row_idx, col_idx, val in mapping_s3:
                if row_idx < len(t.rows):
                    t.cell(row_idx, col_idx).text = str(val)

    # --- SLIDE 4: 4 Biểu đồ Line Markers ---
    slide4 = prs.slides[3]
    chart_shapes = [s for s in slide4.shapes if s.has_chart]
    if len(chart_shapes) >= 4:
        # Căn chỉnh kích thước và vị trí 4 biểu đồ đối xứng 2x2
        chart_w = 5350000
        chart_h = 2800000
        x1, x2 = 550000, 6350000
        y1, y2 = 600000, 3550000

        chart_shapes[0].left, chart_shapes[0].top = x1, y1
        chart_shapes[0].width, chart_shapes[0].height = chart_w, chart_h

        chart_shapes[1].left, chart_shapes[1].top = x2, y1
        chart_shapes[1].width, chart_shapes[1].height = chart_w, chart_h

        chart_shapes[2].left, chart_shapes[2].top = x1, y2
        chart_shapes[2].width, chart_shapes[2].height = chart_w, chart_h

        chart_shapes[3].left, chart_shapes[3].top = x2, y2
        chart_shapes[3].width, chart_shapes[3].height = chart_w, chart_h

        # Chart 1: Hỏng hóc phát sinh và KPN tổ GALA
        update_chart_xml_cache(
            chart_shapes[0].chart,
            new_cat=f"T{month}",
            series_vals=[summary_data["s2"]["hh_ps_trong_thang"], summary_data["s2"]["kpn_trong_thang"], summary_data["add_truoc_2025"]]
        )
        # Chart 2: ADD tồn và ADD khắc phục tổ GAL/LAV
        update_chart_xml_cache(
            chart_shapes[1].chart,
            new_cat=f"T{month:02d}",
            series_vals=[summary_data["s3"]["add_ton_cuoi"], summary_data["s2"]["add_kp_trong_thang"], summary_data["s3"]["add_ton_cuoi"], summary_data["kpi_target"]]
        )
        # Chart 3: ITEM CLDV đóng/mở theo tháng
        update_chart_xml_cache(
            chart_shapes[2].chart,
            new_cat=f"Tháng {month}",
            series_vals=[summary_data["s2"]["item_cldv_mo"], summary_data["s3"]["item_cldv_dong"], summary_data["s3"]["item_cldv_cuoi"]]
        )
        # Chart 4: ITEM CLDV THEO ĐỘI TÀU
        f = summary_data["fleet_cldv"]
        update_chart_xml_cache(
            chart_shapes[3].chart,
            new_cat=f"Tháng {month}",
            series_vals=[f["A321"], f["A350"], f["B787"], f["A320"]]
        )

    # --- ĐỌC BÁO CÁO TUẦN CHỐT (WORD) ĐỂ CẬP NHẬT SLIDE 5, 6, 7, 8 ---
    weekly_docx = weekly_docx_path or find_weekly_docx(DEFAULT_NETWORK_WEEKLY_DIR, end_week)
    if not weekly_docx or not os.path.exists(weekly_docx):
        # Fallback local weekly dir
        fallback_w_dir = os.path.join(base_dir, "..", "SKILL BAO CAO TUAN")
        weekly_docx = find_weekly_docx(fallback_w_dir, end_week)

    if weekly_docx and os.path.exists(weekly_docx):
        print(f"Đọc dữ liệu bổ trợ từ Báo cáo tuần chốt: {weekly_docx}")
        doc_w = docx.Document(weekly_docx)

        # SLIDE 5: Lấy nguyên bảng đánh giá trong báo cáo tuần chốt (Table 1 trong Word)
        if len(doc_w.tables) > 1 and len(prs.slides) > 4:
            slide5 = prs.slides[4]
            for shape in slide5.shapes:
                if shape.has_table:
                    copy_docx_table_to_pptx(doc_w.tables[1], shape.table, font_size_pt=8.5)
                    # Căn chỉnh bảng khớp với trang slide
                    shape.left = 400000
                    shape.top = 650000
                    shape.width = 11400000
                    t5 = shape.table
                    t5.columns[0].width = 500000
                    t5.columns[1].width = 1800000
                    t5.columns[2].width = 2200000
                    t5.columns[3].width = 3000000
                    t5.columns[4].width = 3900000
                    for r_idx, r in enumerate(t5.rows):
                        r.height = pptx.util.Pt(14)
                        for c in r.cells:
                            c.margin_top = pptx.util.Pt(1.5)
                            c.margin_bottom = pptx.util.Pt(1.5)
                            c.margin_left = pptx.util.Pt(3)
                            c.margin_right = pptx.util.Pt(3)
                            for p in c.text_frame.paragraphs:
                                p.font.size = pptx.util.Pt(8.5) if r_idx > 0 else pptx.util.Pt(9)
                                p.space_before = pptx.util.Pt(0)
                                p.space_after = pptx.util.Pt(0)
                                p.line_spacing = 1.05

                    diff_add_val = summary_data["diff_add"]
                    diff_item_val = summary_data["diff_item"]
                    ton_dau = summary_data["s2"]["add_ton_dau"]
                    ton_cuoi = summary_data["s3"]["add_ton_cuoi"]
                    item_dau = summary_data["s2"]["item_cldv_dau"]
                    item_cuoi = summary_data["s3"]["item_cldv_cuoi"]
                    prev_m = month - 1 if month > 1 else 12

                    if len(t5.rows) > 1 and len(t5.columns) > 2:
                        txt_eval_add = f"Tháng {month} giảm {abs(int(diff_add_val))} ADD so với tháng {prev_m} (từ {ton_dau} xuống {ton_cuoi} ADD)" if int(diff_add_val) < 0 else f"Tháng {month} tăng {abs(int(diff_add_val))} ADD so với tháng {prev_m} (từ {ton_dau} lên {ton_cuoi} ADD)"
                        t5.cell(1, 2).text = txt_eval_add
                    if len(t5.rows) > 2 and len(t5.columns) > 2:
                        txt_eval_item = f"Tháng {month} giảm {abs(int(diff_item_val))} items so với tháng {prev_m} (từ {item_dau} xuống {item_cuoi} item), trong đó đội tàu A350 giảm xuống {summary_data['fleet_cldv']['A350']} item"
                        t5.cell(2, 2).text = txt_eval_item
                    print("-> Đã sao chép và chuẩn hóa Bảng đánh giá CLDV từ Báo cáo tuần sang Slide 5.")
                    break

        # SLIDE 6: Kế hoạch thực hiện -> Bảng 2 trong Word
        if len(doc_w.tables) > 2 and len(prs.slides) > 5:
            slide6 = prs.slides[5]
            for shape in slide6.shapes:
                if shape.has_text_frame and "KẾ HOẠCH" in shape.text_frame.text.upper():
                    shape.text_frame.text = f"KẾT QUẢ THỰC HIỆN THEO KẾ HOẠCH THÁNG {month}"
                elif shape.has_table:
                    copy_docx_table_to_pptx(doc_w.tables[2], shape.table, font_size_pt=8.5)
                    shape.left = 400000
                    shape.top = 650000
                    shape.width = 11400000
                    t6 = shape.table
                    for r_idx, r in enumerate(t6.rows):
                        r.height = pptx.util.Pt(14)
                        for c in r.cells:
                            c.margin_top = pptx.util.Pt(1.5)
                            c.margin_bottom = pptx.util.Pt(1.5)
                            c.margin_left = pptx.util.Pt(3)
                            c.margin_right = pptx.util.Pt(3)
                            for p in c.text_frame.paragraphs:
                                p.font.size = pptx.util.Pt(8.5) if r_idx > 0 else pptx.util.Pt(9)
                                p.space_before = pptx.util.Pt(0)
                                p.space_after = pptx.util.Pt(0)
                                p.line_spacing = 1.05
                    # Chuẩn hóa tiêu đề cột
                    if len(t6.columns) > 4:
                        t6.cell(0, 4).text = f"Kế hoạch thực hiện tháng {month}"
                    if len(t6.columns) > 5:
                        t6.cell(0, 5).text = f"Kết quả thực hiện tháng {month}"
                    print(f"-> Đã cập nhật Bảng kết quả thực hiện kế hoạch tháng {month} trên Slide 6.")

        # SLIDE 7: Phát sinh lưu ý trong tháng -> Bảng 3 trong Word
        if len(prs.slides) > 6:
            slide7 = prs.slides[6]
            for shape in slide7.shapes:
                if shape.has_text_frame:
                    txt = shape.text_frame.text.strip()
                    if "CÁC PHÁT SINH" in txt.upper():
                        shape.text_frame.text = f"CÁC PHÁT SINH LƯU Ý TRONG THÁNG {month}"
                    elif "/" in txt and len(txt) <= 10:
                        shape.text_frame.text = date_str
                elif shape.has_table and len(doc_w.tables) > 3:
                    t_w3 = doc_w.tables[3]
                    t7 = shape.table
                    adjust_pptx_table_rows(t7, len(t_w3.rows))
                    # Nếu bảng PPTX có cột STT (6 cột) mà Word có 5 cột
                    if len(t7.columns) == 6 and len(t_w3.columns) == 5:
                        for r_idx in range(len(t_w3.rows)):
                            t7.cell(r_idx, 0).text = "STT" if r_idx == 0 else str(r_idx)
                            for c_idx in range(5):
                                t7.cell(r_idx, c_idx + 1).text = t_w3.rows[r_idx].cells[c_idx].text.strip()
                    else:
                        copy_docx_table_to_pptx(t_w3, t7, font_size_pt=9.5)
                    
                    # Set font size cho toàn bộ ô trong bảng Slide 7
                    for r in t7.rows:
                        for cell in r.cells:
                            for p in cell.text_frame.paragraphs:
                                p.font.size = pptx.util.Pt(9.5)
                    print(f"-> Đã cập nhật Bảng phát sinh lưu ý tháng {month} trên Slide 7.")

        # SLIDE 8: Kế hoạch thực hiện tháng tới -> Bảng 4 trong Word
        if len(doc_w.tables) > 4 and len(prs.slides) > 7:
            slide8 = prs.slides[7]
            next_m = month + 1 if month < 12 else 1
            for shape in slide8.shapes:
                if shape.has_text_frame and "KẾ HOẠCH" in shape.text_frame.text.upper():
                    shape.text_frame.text = f"KẾ HOẠCH THỰC HIỆN THÁNG {next_m}"
                elif shape.has_table:
                    copy_docx_table_to_pptx(doc_w.tables[4], shape.table, font_size_pt=9.5)
                    t8 = shape.table
                    if len(t8.columns) > 4:
                        t8.cell(0, 4).text = f"Kế hoạch thực hiện tháng {next_m}"
                    print(f"-> Đã cập nhật Bảng kế hoạch tháng {next_m} trên Slide 8.")
    else:
        print(f"Lưu ý: Chưa tìm thấy file Word tuần {end_week}, Slide 5-8 giữ nguyên theo template mẫu.")

    # Chuẩn hóa 100% font chữ sang Times New Roman cho toàn bộ slide
    apply_tnr_to_presentation(prs)

    try:
        prs.save(output_pptx)
        print(f"=== ĐÃ XUẤT BÁO CÁO THÁNG THÀNH CÔNG: {output_pptx} ===")
    except PermissionError:
        alt_output = output_pptx.replace(".pptx", " (Can chinh).pptx")
        prs.save(alt_output)
        print(f"Lưu ý: File {output_pptx} đang được mở trong ứng dụng khác. Đã lưu sang: {alt_output}")

    # Đồng bộ lưu một bản vào thư mục dự án cục bộ nếu output là đường dẫn mạng
    local_target_dir = os.path.join(base_dir, f"THANG {month}")
    local_output_pptx = os.path.join(local_target_dir, f"BAO CAO THANG {month} {year} - GALA.pptx")
    if os.path.abspath(output_pptx) != os.path.abspath(local_output_pptx):
        os.makedirs(local_target_dir, exist_ok=True)
        try:
            prs.save(local_output_pptx)
            print(f"-> Đã đồng bộ lưu bản cục bộ tại: {local_output_pptx}")
        except PermissionError:
            alt_local = local_output_pptx.replace(".pptx", " (Can chinh).pptx")
            prs.save(alt_local)
            print(f"-> Đã đồng bộ lưu bản cục bộ tại: {alt_local}")

    return output_pptx


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Sinh file PowerPoint báo cáo tháng Tổ Galley - Lavatory")
    parser.add_argument("--month", type=int, required=True, help="Tháng báo cáo (vd: 10)")
    parser.add_argument("--start-week", type=int, required=True, help="Tuần bắt đầu (vd: 41)")
    parser.add_argument("--end-week", type=int, required=True, help="Tuần kết thúc (vd: 44)")
    parser.add_argument("--year", type=int, default=2026, help="Năm báo cáo (mặc định: 2026)")
    parser.add_argument("--template-pptx", type=str, default=None, help="Đường dẫn file PPTX template")
    parser.add_argument("--output-pptx", type=str, default=None, help="Đường dẫn lưu file PPTX đầu ra")
    parser.add_argument("--weekly-docx", type=str, default=None, help="Đường dẫn file Word báo cáo tuần chốt")
    parser.add_argument("--summary-json", type=str, default=None, help="Đường dẫn file JSON tóm tắt số liệu")
    args = parser.parse_args()

    generate_monthly_report(
        month=args.month,
        start_week=args.start_week,
        end_week=args.end_week,
        year=args.year,
        template_pptx=args.template_pptx,
        output_pptx=args.output_pptx,
        weekly_docx_path=args.weekly_docx,
        summary_json=args.summary_json
    )
