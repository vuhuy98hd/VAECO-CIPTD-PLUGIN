#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
log_parser.py - Công cụ bóc tách và phân tích Live Log Console AMOS (APN 8)
Loại bỏ truy vấn hệ thống/nhiễu, trích xuất bảng nghiệp vụ và điều kiện lọc.
"""

import sys
import re
import argparse
import pandas as pd

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

# Danh sách bảng hệ thống / phân quyền / cấu hình giao diện (nhiễu)
SYSTEM_NOISE_TABLES = {
    'sign', 'hardware_workplace', 'user_setting', 'user_access',
    'sp_shift_assign', 'sp_user_availability', 'xml_rule', 'xml_rule_set_elt',
    'form_config', 'form_element_properties', 'form_validation_rules',
    'amos_dummy', 'db_link', 'pdf_config', 'report_form_numbers',
    'report_generator_report'
}

def parse_amos_log(file_path):
    """Đọc file Excel hoặc text log AMOS, lọc và phân tích câu truy vấn SQL."""
    if file_path.endswith('.xlsx') or file_path.endswith('.xls'):
        df = pd.read_excel(file_path)
    elif file_path.endswith('.csv'):
        df = pd.read_csv(file_path)
    else:
        # Giả định file text tab-separated hoặc text thông thường
        lines = open(file_path, 'r', encoding='utf-8', errors='ignore').readlines()
        df = pd.DataFrame({'Description': lines})

    desc_col = 'Description' if 'Description' in df.columns else df.columns[-1]
    
    business_queries = []
    seen_queries = set()
    table_freq = {}

    for idx, row in df.iterrows():
        text = str(row[desc_col]).strip()
        if 'SELECT' not in text.upper():
            continue

        # Chuẩn hóa xóa tiền tố (2ms/1rows/0.1kb)
        clean_sql = re.sub(r'^\(\d+ms(?:/\d+rows/[^\)]+)?\)\s*', '', text)
        
        # Bóc tách Java BO comment
        m_bo = re.search(r'/\*\s*([^\*]+)\s*\*/', clean_sql)
        bo_class = m_bo.group(1).strip() if m_bo else 'Unknown'
        sql_body = clean_sql.split('/*')[0].strip()

        # Tìm các bảng trong câu truy vấn
        tables = re.findall(r'(?:FROM|JOIN)\s+([a-zA-Z0-9_]+)', sql_body, re.IGNORECASE)
        tables = [t.lower() for t in tables]

        # Kiểm tra xem có phải toàn bộ là bảng nhiễu hệ thống không
        is_system = all(t in SYSTEM_NOISE_TABLES for t in tables) if tables else False
        if is_system:
            continue

        for t in tables:
            if t not in SYSTEM_NOISE_TABLES:
                table_freq[t] = table_freq.get(t, 0) + 1

        # Tránh trùng lặp câu query giống hệt nhau
        norm_key = re.sub(r'\s+', ' ', sql_body)
        if norm_key not in seen_queries:
            seen_queries.add(norm_key)
            business_queries.append({
                'row_index': idx,
                'bo_class': bo_class,
                'sql': sql_body,
                'tables': [t for t in tables if t not in SYSTEM_NOISE_TABLES]
            })

    return business_queries, table_freq

def print_summary(business_queries, table_freq):
    print("=" * 80)
    print(f"BÁO CÁO PHÂN TÍCH LIVE LOG AMOS (Tổng số query nghiệp vụ: {len(business_queries)})")
    print("=" * 80)
    
    print("\n[1] CÁC BẢNG DỮ LIỆU NGHIỆP VỤ ĐƯỢC TRUY VẤN (Tần suất xuất hiện):")
    for tbl, count in sorted(table_freq.items(), key=lambda x: x[1], reverse=True):
        print(f"  • {tbl:30} : {count} lần")

    print("\n[2] DANH SÁCH CÁC TRUY VẤN NGHIỆP VỤ CỐT LÕI (Loại bỏ nhiễu):")
    for i, q in enumerate(business_queries, 1):
        print(f"\n--- [Query #{i}] (Dòng {q['row_index']}) | Java BO: {q['bo_class']} ---")
        print(f"Bảng: {', '.join(q['tables'])}")
        print(f"SQL:  {q['sql'][:300]}..." if len(q['sql']) > 300 else f"SQL:  {q['sql']}")

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Cách dùng: python log_parser.py <duong_dan_file_log.xlsx>")
        sys.exit(1)
    
    b_queries, tbl_freq = parse_amos_log(sys.argv[1])
    print_summary(b_queries, tbl_freq)
