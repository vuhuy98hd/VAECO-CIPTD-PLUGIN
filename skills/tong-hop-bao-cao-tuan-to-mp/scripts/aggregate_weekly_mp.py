#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
aggregate_weekly_mp.py - Tự động tổng hợp Báo cáo tuần toàn diện các tổ về Tổ MP (CiTPD)
Thuộc Plugin: vaeco-citpd-plugin
Tác quyền: Chi nhánh Bảo dưỡng Nội thất máy bay (CiTPD) - VAECO
"""

import os
import sys
import re
import copy
import glob
import argparse
import docx
import openpyxl

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

def log_info(msg):
    sys.stderr.write(f"[INFO] {msg}\n")
    sys.stderr.flush()

def log_warn(msg):
    sys.stderr.write(f"[WARN] {msg}\n")
    sys.stderr.flush()

def log_err(msg):
    sys.stderr.write(f"[ERROR] {msg}\n")
    sys.stderr.flush()

def parse_num(val):
    if val is None:
        return 0
    s = str(val).strip().replace(',', '').replace('+', '')
    if not s or s.lower() == 'nil' or s.lower() == 'n/a':
        return 0
    try:
        return int(float(s))
    except ValueError:
        return 0

def find_file_by_patterns(folder, patterns, ext='.docx'):
    for f in glob.glob(os.path.join(folder, f'*{ext}')):
        if '~$' in f:
            continue
        base = os.path.basename(f).upper()
        for p in patterns:
            if p.upper() in base:
                return f
    return None

def extract_table0_metrics(doc):
    if not doc.tables:
        return {}
    t0 = doc.tables[0]
    metrics = {}
    for r_idx in range(1, len(t0.rows)):
        row = t0.rows[r_idx]
        cells = [c.text.strip() for c in row.cells]
        stt = cells[0].replace(',', '.') if len(cells) > 0 else ''
        val_str = cells[2] if len(cells) > 2 else (cells[1] if len(cells) > 1 else '0')
        metrics[r_idx] = parse_num(val_str)
        if stt:
            metrics[stt] = parse_num(val_str)
    return metrics

def run_pipeline(week_folder, template_doc_path, template_xlsx_path, output_doc_path, output_xlsx_path, week_num=None):
    if not os.path.exists(week_folder):
        log_err(f"Thư mục tuần không tồn tại: {week_folder}")
        sys.exit(1)

    # Detect week number from folder name if not provided
    if week_num is None:
        match = re.search(r'(?:TUAN|T)[\s_-]*(\d+)', os.path.basename(week_folder).upper())
        if match:
            week_num = int(match.group(1))
        else:
            week_num = 44
    log_info(f"Khởi động tổng hợp báo cáo cho Tuần: {week_num}")

    # 1. Quét tìm 11 file thành phần theo từ khóa
    log_info(f"Đang quét thư mục tuần: {week_folder}")
    files = {
        'RTVD': find_file_by_patterns(week_folder, ['RTVD']),
        'IFEC': find_file_by_patterns(week_folder, ['IFEC', 'IFE']),
        'YFC': find_file_by_patterns(week_folder, ['YFC']),
        'GALA': find_file_by_patterns(week_folder, ['GALA', 'LAVATORY']),
        'LAMINATE': find_file_by_patterns(week_folder, ['LAMINATE']),
        'OTHER': find_file_by_patterns(week_folder, ['OTHER']),
        'GHE C/YD': find_file_by_patterns(week_folder, ['GHE C', 'C - YD', 'C&YD']),
        'CiHAL': find_file_by_patterns(week_folder, ['CiHAL']),
        'CiSGL': find_file_by_patterns(week_folder, ['CiSGL']),
        'CiR&P': find_file_by_patterns(week_folder, ['CiR&P', 'SỬA CHỮA', 'R&P']),
        'TO EE': find_file_by_patterns(week_folder, ['TO EE', 'ENGINEERING']),
        'CIHAB': find_file_by_patterns(week_folder, ['FINAL', 'CIHAB'], ext='.xlsx'),
        'CISGB': find_file_by_patterns(week_folder, ['CISGB'], ext='.xlsx'),
        'CHI SO': find_file_by_patterns(week_folder, ['CHỈ SỐ', 'CHI SO'], ext='.xlsx'),
    }

    missing = [k for k, v in files.items() if v is None and k not in ['CHI SO']]
    for k, v in files.items():
        status = os.path.basename(v) if v else 'CHƯA TÌM THẤY'
        log_info(f"  • {k:<10}: {status}")

    if missing:
        log_warn(f"Cảnh báo: Có {len(missing)} đơn vị/tổ chưa có file trong thư mục: {', '.join(missing)}")

    # Mở tài liệu Word các tổ
    docs = {}
    for k in ['RTVD', 'IFEC', 'YFC', 'GALA', 'LAMINATE', 'OTHER', 'GHE C/YD', 'CiHAL', 'CiSGL', 'CiR&P', 'TO EE']:
        if files[k]:
            docs[k] = docx.Document(files[k])

    # 2. Bóc tách Table 0 từ 7 tổ chuyên môn
    teams_order = ['RTVD', 'IFEC', 'YFC', 'GALA', 'LAMINATE', 'OTHER', 'GHE C/YD']
    team_metrics = {}
    for tm in teams_order:
        if tm in docs:
            team_metrics[tm] = extract_table0_metrics(docs[tm])
        else:
            team_metrics[tm] = {}

    # 3. Đọc KPI mục tiêu từ file Excel nếu có
    kpi_targets = {}
    src_xlsx = files['CHI SO'] if files['CHI SO'] else template_xlsx_path
    if os.path.exists(src_xlsx):
        wb_cs = openpyxl.load_workbook(src_xlsx, data_only=True, read_only=True)
        if 'muc tieu' in wb_cs.sheetnames:
            ws_mt = wb_cs['muc tieu']
            for row in ws_mt.iter_rows(values_only=True):
                w_label = str(row[0] or '')
                if str(week_num) in w_label:
                    kpi_vals = [parse_num(v) for v in row[1:8]]
                    for i, tname in enumerate(['GHE C/YD', 'YFC', 'IFEC', 'LAMINATE', 'GALA', 'RTVD', 'OTHER']):
                        if i < len(kpi_vals):
                            kpi_targets[tname] = kpi_vals[i]
                    break
        wb_cs.close()

    # 4. Cập nhật file Excel CHỈ SỐ HỎNG HÓC CÁC TUẦN (Bảo toàn 100% công thức)
    log_info("Bắt đầu cập nhật file Excel theo dõi chỉ số tuần (Sheet2)...")
    wb_out = openpyxl.load_workbook(src_xlsx, data_only=False)
    if 'Sheet2' in wb_out.sheetnames:
        ws2 = wb_out['Sheet2']
        team_col_map = {
            'RTVD': 4,
            'IFEC': 5,
            'YFC': 6,
            'GALA': 7,
            'LAMINATE': 8,
            'OTHER': 9,
            'GHE C/YD': 10
        }
        for r_idx in range(1, 18):
            row_excel = r_idx + 1
            for tm, col_idx in team_col_map.items():
                m_val = team_metrics[tm].get(r_idx, 0)
                ws2.cell(row=row_excel, column=col_idx).value = m_val if m_val > 0 else None
                
        ws2.cell(row=20, column=2).value = f"8 | KPI mục tiêu các tổ  tuần {week_num}"
        for tm, col_idx in team_col_map.items():
            if tm in kpi_targets:
                ws2.cell(row=20, column=col_idx).value = kpi_targets[tm]

    os.makedirs(os.path.dirname(os.path.abspath(output_xlsx_path)), exist_ok=True)
    wb_out.save(output_xlsx_path)
    log_info(f"Đã xuất thành công file Excel cập nhật: {output_xlsx_path}")

    # 5. Khởi tạo Master Word từ Template
    log_info("Bắt đầu xử lý báo cáo Master Word của Tổ MP...")
    if not os.path.exists(template_doc_path):
        log_err(f"File template docx không tồn tại: {template_doc_path}")
        sys.exit(1)

    doc_master = docx.Document(template_doc_path)
    
    # Cập nhật Bảng T00 (Bảng tổng hợp số liệu tuần của 7 tổ)
    t00 = doc_master.tables[0]
    col_map_t00 = {
        'RTVD': 3,
        'IFEC': 4,
        'YFC': 5,
        'GALA': 6,
        'LAMINATE': 7,
        'OTHER': 8,
        'GHE C/YD': 9
    }
    
    for r_idx in range(1, 18):
        total = 0
        for tm, c_idx in col_map_t00.items():
            val = team_metrics[tm].get(r_idx, 0)
            total += val
            t00.rows[r_idx].cells[c_idx].text = str(val) if val > 0 else '0'
        t00.rows[r_idx].cells[2].text = str(total)
        
    total_r18 = 0
    for tm, c_idx in col_map_t00.items():
        v17 = team_metrics[tm].get(17, 0)
        v15 = team_metrics[tm].get(15, 0)
        v18 = v17 + v15
        total_r18 += v18
        t00.rows[18].cells[c_idx].text = str(v18)
    t00.rows[18].cells[2].text = str(total_r18)

    total_kpi = 0
    for tm, c_idx in col_map_t00.items():
        k_val = kpi_targets.get(tm, parse_num(t00.rows[19].cells[c_idx].text))
        total_kpi += k_val
        t00.rows[19].cells[c_idx].text = str(k_val)
    t00.rows[19].cells[2].text = str(total_kpi)
    t00.rows[19].cells[1].text = f"KPI mục tiêu các tổ  Tuần {week_num}"

    for tm, c_idx in col_map_t00.items():
        v18 = parse_num(t00.rows[18].cells[c_idx].text)
        k_val = parse_num(t00.rows[19].cells[c_idx].text)
        t00.rows[20].cells[c_idx].text = "Đạt" if v18 <= k_val else "Không đạt"
    t00.rows[20].cells[2].text = "Đạt" if total_r18 <= total_kpi else "Không đạt"

    tot_add_chg = 0
    for tm, c_idx in col_map_t00.items():
        chg = team_metrics[tm].get(14, 0) - team_metrics[tm].get(1, 0)
        tot_add_chg += chg
        t00.rows[21].cells[c_idx].text = str(chg)
    t00.rows[21].cells[2].text = str(tot_add_chg)

    tot_cldv_chg = 0
    for tm, c_idx in col_map_t00.items():
        chg = team_metrics[tm].get(17, 0) - team_metrics[tm].get(4, 0)
        tot_cldv_chg += chg
        t00.rows[22].cells[c_idx].text = str(chg)
    t00.rows[22].cells[2].text = str(tot_cldv_chg)

    # 6. Ghép các bảng từ 11 file thành phần vào Master docx
    table_replacements = [
        # RTVD (T02..T06)
        (2, 'RTVD', 1), (3, 'RTVD', 2), (4, 'RTVD', 3), (5, 'RTVD', 4), (6, 'RTVD', 5),
        # IFEC (T07..T12)
        (7, 'IFEC', 6), (8, 'IFEC', 1), (9, 'IFEC', 2), (10, 'IFEC', 3), (11, 'IFEC', 4), (12, 'IFEC', 5),
        # YFC (T13..T17)
        (13, 'YFC', 1), (14, 'YFC', 2), (16, 'YFC', 5), (17, 'YFC', 6),
        # GALA (T18..T22)
        (18, 'GALA', 1), (19, 'GALA', 2), (20, 'GALA', 3), (21, 'GALA', 4), (22, 'GALA', 5),
        # LAMINATE (T23..T27)
        (23, 'LAMINATE', 1), (24, 'LAMINATE', 2), (25, 'LAMINATE', 3), (26, 'LAMINATE', 4), (27, 'LAMINATE', 5),
        # OTHER (T28..T32)
        (28, 'OTHER', 1), (29, 'OTHER', 2), (30, 'OTHER', 3), (31, 'OTHER', 4), (32, 'OTHER', 5),
        # GHE C/YD (T33..T37)
        (33, 'GHE C/YD', 1), (34, 'GHE C/YD', 2), (35, 'GHE C/YD', 3), (36, 'GHE C/YD', 4), (37, 'GHE C/YD', 5),
        # CiHAL (T49..T54)
        (49, 'CiHAL', 0), (50, 'CiHAL', 1), (51, 'CiHAL', 2), (52, 'CiHAL', 3), (53, 'CiHAL', 4), (54, 'CiHAL', 5),
        # CiSGL (T55..T60)
        (55, 'CiSGL', 0), (56, 'CiSGL', 1), (57, 'CiSGL', 2), (58, 'CiSGL', 3), (59, 'CiSGL', 4), (60, 'CiSGL', 5),
        # CiR&P (T61..T64)
        (61, 'CiR&P', 0), (62, 'CiR&P', 1), (63, 'CiR&P', 2), (64, 'CiR&P', 3),
        # TO EE (T65..T68)
        (65, 'TO EE', 0), (66, 'TO EE', 1), (67, 'TO EE', 2), (68, 'TO EE', 3),
    ]

    for tgt_idx, src_tm, src_tidx in table_replacements:
        if src_tm in docs and src_tidx < len(docs[src_tm].tables):
            src_tbl = docs[src_tm].tables[src_tidx]
            tgt_tbl = doc_master.tables[tgt_idx]
            parent = tgt_tbl._element.getparent()
            new_elem = copy.deepcopy(src_tbl._element)
            parent.replace(tgt_tbl._element, new_elem)

    # Xử lý ghép YFC T15
    if 'YFC' in docs and len(docs['YFC'].tables) >= 5:
        t_yfc3 = docs['YFC'].tables[3]
        t_yfc4 = docs['YFC'].tables[4]
        tgt_t15 = doc_master.tables[15]
        while len(tgt_t15.rows) < 2:
            tgt_t15.add_row()
        for c in range(min(len(t_yfc3.rows[0].cells), len(tgt_t15.columns))):
            tgt_t15.rows[0].cells[c].text = t_yfc3.rows[0].cells[c].text
        for c in range(min(len(t_yfc4.rows[0].cells), len(tgt_t15.columns))):
            tgt_t15.rows[1].cells[c].text = t_yfc4.rows[0].cells[c].text

    # 7. Trích xuất CIHAB (FINAL.xlsx) vào T38..T43
    if files['CIHAB']:
        wb_cihab = openpyxl.load_workbook(files['CIHAB'], read_only=True, data_only=True)
        sheet_w = f"Tuần {week_num}" if f"Tuần {week_num}" in wb_cihab.sheetnames else wb_cihab.sheetnames[0]
        ws_ch = wb_cihab[sheet_w]
        
        ch_rows = {}
        for r_idx, r in enumerate(ws_ch.iter_rows(values_only=True), start=1):
            ch_rows[r_idx] = [str(v or '').strip() for v in r[:10]]
        wb_cihab.close()

        def fill_table_from_excel_rows(tgt_tbl, start_r, end_r, max_cols=None):
            valid_rows = []
            for r in range(start_r, end_r + 1):
                rvals = ch_rows.get(r, [])
                if any(rvals):
                    valid_rows.append(rvals)
            if not valid_rows:
                return
            while len(tgt_tbl.rows) < len(valid_rows):
                tgt_tbl.add_row()
            while len(tgt_tbl.rows) > len(valid_rows):
                tgt_tbl._element.remove(tgt_tbl.rows[-1]._element)
            cols_limit = max_cols or len(tgt_tbl.columns)
            for i, rvals in enumerate(valid_rows):
                for j in range(min(len(rvals), cols_limit, len(tgt_tbl.rows[i].cells))):
                    tgt_tbl.rows[i].cells[j].text = rvals[j]

        fill_table_from_excel_rows(doc_master.tables[38], 49, 51)
        fill_table_from_excel_rows(doc_master.tables[39], 54, 65)
        fill_table_from_excel_rows(doc_master.tables[40], 103, 104)
        fill_table_from_excel_rows(doc_master.tables[41], 67, 69)
        fill_table_from_excel_rows(doc_master.tables[42], 108, 122)
        fill_table_from_excel_rows(doc_master.tables[43], 136, 137)

    # 8. Trích xuất CISGB (CISGB.xlsx) vào T44..T48
    if files['CISGB']:
        wb_cisgb = openpyxl.load_workbook(files['CISGB'], read_only=True, data_only=True)
        sheet_w = f"Tuần {week_num}" if f"Tuần {week_num}" in wb_cisgb.sheetnames else 'CiSGB'
        ws_sg = wb_cisgb[sheet_w]
        
        sg_rows = {}
        for r_idx, r in enumerate(ws_sg.iter_rows(values_only=True), start=1):
            sg_rows[r_idx] = [str(v or '').strip() for v in r[:10]]
        wb_cisgb.close()

        def fill_sg_table(tgt_tbl, start_r, end_r, max_cols=None):
            valid_rows = []
            for r in range(start_r, end_r + 1):
                rvals = sg_rows.get(r, [])
                if any(rvals):
                    valid_rows.append(rvals)
            if not valid_rows:
                return
            while len(tgt_tbl.rows) < len(valid_rows):
                tgt_tbl.add_row()
            while len(tgt_tbl.rows) > len(valid_rows):
                tgt_tbl._element.remove(tgt_tbl.rows[-1]._element)
            cols_limit = max_cols or len(tgt_tbl.columns)
            for i, rvals in enumerate(valid_rows):
                for j in range(min(len(rvals), cols_limit, len(tgt_tbl.rows[i].cells))):
                    tgt_tbl.rows[i].cells[j].text = rvals[j]

        fill_sg_table(doc_master.tables[44], 25, 26)
        fill_sg_table(doc_master.tables[45], 33, 41)
        fill_sg_table(doc_master.tables[46], 46, 47)
        fill_sg_table(doc_master.tables[47], 51, 52)
        fill_sg_table(doc_master.tables[48], 57, 65)

    os.makedirs(os.path.dirname(os.path.abspath(output_doc_path)), exist_ok=True)
    doc_master.save(output_doc_path)
    log_info(f"Đã xuất thành công Báo cáo Master Word: {output_doc_path}")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Tự động tổng hợp Báo cáo tuần toàn diện các tổ về Tổ MP")
    parser.add_argument("--week-folder", required=True, help="Thư mục tuần chứa 11 báo cáo thành phần")
    parser.add_argument("--template-doc", required=True, help="Đường dẫn file Word template gốc")
    parser.add_argument("--template-xlsx", required=True, help="Đường dẫn file Excel template gốc")
    parser.add_argument("--output-doc", required=True, help="Đường dẫn file Word Master MP xuất ra")
    parser.add_argument("--output-xlsx", required=True, help="Đường dẫn file Excel chỉ số tuần xuất ra")
    parser.add_argument("--week-num", type=int, default=None, help="Số thứ tự tuần báo cáo (tự động nhận diện nếu để trống)")
    
    args = parser.parse_args()
    try:
        run_pipeline(
            week_folder=args.week_folder,
            template_doc_path=args.template_doc,
            template_xlsx_path=args.template_xlsx,
            output_doc_path=args.output_doc,
            output_xlsx_path=args.output_xlsx,
            week_num=args.week_num
        )
    except Exception as e:
        log_err(f"Lỗi thực thi pipeline: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
