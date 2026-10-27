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
    """Tìm file Word báo cáo tuần chốt (vd: TUAN 44/BAO CAO TUAN 44*.docx)."""
    tuan_dir = os.path.join(weekly_dir, f"TUAN {end_week}")
    if not os.path.exists(tuan_dir):
        # Thử tìm các folder có chứa số tuần
        for d in os.listdir(weekly_dir):
            if f"TUAN {end_week}" in d.upper() or f"TUAN_{end_week}" in d.upper():
                tuan_dir = os.path.join(weekly_dir, d)
                break

    if os.path.exists(tuan_dir):
        # Ưu tiên file có chứa Final hoặc TO GALA
        docx_files = glob.glob(os.path.join(tuan_dir, "*.docx"))
        valid_files = [f for f in docx_files if not os.path.basename(f).startswith("~$")]
        if valid_files:
            # Sắp xếp ưu tiên Final -> không Final
            valid_files.sort(key=lambda x: ("FINAL" in x.upper(), os.path.getmtime(x)), reverse=True)
            return valid_files[0]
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


def copy_docx_table_to_pptx(docx_table, pptx_table):
    """Sao chép nội dung text từ bảng Word sang bảng PowerPoint."""
    min_rows = min(len(docx_table.rows), len(pptx_table.rows))
    min_cols = min(len(docx_table.columns), len(pptx_table.columns))

    for r_idx in range(min_rows):
        for c_idx in range(min_cols):
            cell_txt = docx_table.rows[r_idx].cells[c_idx].text.strip()
            # Giữ nguyên cấu trúc, không làm mất format ô
            p_cell = pptx_table.cell(r_idx, c_idx)
            if cell_txt:
                p_cell.text = cell_txt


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
                    copy_docx_table_to_pptx(doc_w.tables[1], shape.table)
                    print("-> Đã sao chép Bảng đánh giá CLDV từ Báo cáo tuần sang Slide 5.")
                    break

        # SLIDE 6: Kế hoạch tháng trước -> Bảng 2 trong Word
        if len(doc_w.tables) > 2 and len(prs.slides) > 5:
            slide6 = prs.slides[5]
            for shape in slide6.shapes:
                if shape.has_text_frame and "KẾ HOẠCH" in shape.text_frame.text.upper():
                    shape.text_frame.text = f"KẾT QUẢ THỰC HIỆN THEO KẾ HOẠCH THÁNG {month - 1 if month > 1 else 12}"
                elif shape.has_table:
                    copy_docx_table_to_pptx(doc_w.tables[2], shape.table)
                    print("-> Đã cập nhật Bảng kết quả thực hiện kế hoạch trên Slide 6.")

        # SLIDE 7: Phát sinh lưu ý trong tháng
        if len(prs.slides) > 6:
            slide7 = prs.slides[6]
            for shape in slide7.shapes:
                if shape.has_text_frame and "CÁC PHÁT SINH" in shape.text_frame.text.upper():
                    shape.text_frame.text = f"CÁC PHÁT SINH LƯU Ý TRONG THÁNG {month}"
            if len(doc_w.tables) > 3:
                for shape in slide7.shapes:
                    if shape.has_table:
                        copy_docx_table_to_pptx(doc_w.tables[3], shape.table)
                        print("-> Đã cập nhật Bảng phát sinh lưu ý trên Slide 7.")

        # SLIDE 8: Kế hoạch thực hiện tháng tới -> Bảng 4 trong Word
        if len(doc_w.tables) > 4 and len(prs.slides) > 7:
            slide8 = prs.slides[7]
            next_m = month + 1 if month < 12 else 1
            for shape in slide8.shapes:
                if shape.has_text_frame and "KẾ HOẠCH" in shape.text_frame.text.upper():
                    shape.text_frame.text = f"KẾ HOẠCH THỰC HIỆN THÁNG {next_m}"
                elif shape.has_table:
                    copy_docx_table_to_pptx(doc_w.tables[4], shape.table)
                    print(f"-> Đã cập nhật Bảng kế hoạch tháng {next_m} trên Slide 8.")
    else:
        print(f"Lưu ý: Chưa tìm thấy file Word tuần {end_week}, Slide 5-8 giữ nguyên theo template mẫu.")

    prs.save(output_pptx)
    print(f"=== ĐÃ XUẤT BÁO CÁO THÁNG THÀNH CÔNG: {output_pptx} ===")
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
