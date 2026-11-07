#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
diff_checker.py - Công cụ kiểm thử đối soát tự động Cell-by-Cell & Table-by-Table
Thuộc Plugin: vaeco-citpd-plugin
"""

import os
import sys
import openpyxl
import docx
import argparse

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

def check_excel(test_xlsx, golden_xlsx, sheet_name='Sheet2'):
    print(f"\n==========================================")
    print(f"[DIFF EXCEL] Sheet: {sheet_name}")
    print(f"Test  : {test_xlsx}")
    print(f"Golden: {golden_xlsx}")
    print(f"==========================================")
    
    wb_t = openpyxl.load_workbook(test_xlsx, data_only=False)
    wb_g = openpyxl.load_workbook(golden_xlsx, data_only=False)
    
    ws_t = wb_t[sheet_name]
    ws_g = wb_g[sheet_name]
    
    total_cells = 0
    diff_cells = []
    formula_count = 0
    
    for r in range(1, 24):
        for c in range(1, 11):
            val_t = ws_t.cell(r, c).value
            val_g = ws_g.cell(r, c).value
            
            s_t = '' if val_t is None else str(val_t).strip()
            s_g = '' if val_g is None else str(val_g).strip()
            
            if not s_t and not s_g:
                continue
                
            total_cells += 1
            if s_g.startswith('='):
                formula_count += 1
                if s_t != s_g:
                    diff_cells.append((r, c, f"Formula: {s_t}", f"Formula: {s_g}"))
                continue
                
            try:
                f_t = float(s_t) if s_t else 0.0
                f_g = float(s_g) if s_g else 0.0
                if abs(f_t - f_g) > 1e-4:
                    diff_cells.append((r, c, s_t, s_g))
            except ValueError:
                if s_t != s_g:
                    diff_cells.append((r, c, s_t, s_g))
                    
    wb_t.close()
    wb_g.close()
    
    match_rate = ((total_cells - len(diff_cells)) / total_cells * 100) if total_cells > 0 else 100.0
    print(f"Tổng số ô đã kiểm tra     : {total_cells}")
    print(f"Công thức bảo toàn nguyên vẹn: {formula_count}")
    print(f"Số ô lệch giá trị          : {len(diff_cells)}")
    print(f"Tỷ lệ khớp                 : {match_rate:.2f}%")
    return len(diff_cells) == 0

def check_docx(test_docx, golden_docx):
    print(f"\n==========================================")
    print(f"[DIFF WORD] 69 Bảng Biểu")
    print(f"Test  : {test_docx}")
    print(f"Golden: {golden_docx}")
    print(f"==========================================")
    
    doc_t = docx.Document(test_docx)
    doc_g = docx.Document(golden_docx)
    
    match_count = 0
    diff_tables = []
    
    for t_idx in range(min(len(doc_t.tables), len(doc_g.tables))):
        tt = doc_t.tables[t_idx]
        tg = doc_g.tables[t_idx]
        
        t_rows = len(tt.rows)
        g_rows = len(tg.rows)
        
        tbl_diffs = []
        for r in range(max(t_rows, g_rows)):
            if r >= t_rows or r >= g_rows:
                tbl_diffs.append((r, "Lệch số lượng hàng", []))
                break
            ct = [c.text.strip().replace('\n', ' ') for c in tt.rows[r].cells]
            cg = [c.text.strip().replace('\n', ' ') for c in tg.rows[r].cells]
            if ct != cg:
                tbl_diffs.append((r, ct, cg))
                
        if not tbl_diffs:
            match_count += 1
        else:
            diff_tables.append((t_idx, tbl_diffs))
            
    print(f"Số bảng khớp hoàn hảo: {match_count} / {len(doc_g.tables)}")
    print(f"Tỷ lệ khớp bảng     : {(match_count / len(doc_g.tables) * 100):.2f}%")
    return len(diff_tables) == 0

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Diff Checker cho Báo Cáo Tuần MP")
    parser.add_argument("--test-docx", help="File Word kết quả kiểm thử")
    parser.add_argument("--golden-docx", help="File Word đối chứng gốc")
    parser.add_argument("--test-xlsx", help="File Excel kết quả kiểm thử")
    parser.add_argument("--golden-xlsx", help="File Excel đối chứng gốc")
    
    args = parser.parse_args()
    if args.test_xlsx and args.golden_xlsx:
        check_excel(args.test_xlsx, args.golden_xlsx)
    if args.test_docx and args.golden_docx:
        check_docx(args.test_docx, args.golden_docx)
