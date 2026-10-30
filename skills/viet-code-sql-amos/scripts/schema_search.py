#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
schema_search.py - Công cụ tra cứu tích hợp cho AMOS Data Dictionary & VAECO Data Structure Manual
Hỗ trợ:
1. Tra cứu siêu tốc (< 5ms) qua SQLite DB (amos_schema.db) hoặc fallback CSV
2. Tra cứu từ khóa trong tên bảng và tên cột
3. Tra cứu nhanh các khóa ngoại [I] và khóa chính [P]
4. Tra cứu logic nghiệp vụ và câu lệnh SQL mẫu từ VAECO Data Structure Manual (vaeco_data_structure_manual.md)
"""

import sys
import os
import argparse
import sqlite3
import re

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

def find_resource_path(filename):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    skill_dir = os.path.abspath(os.path.join(script_dir, '..'))
    
    candidates = [
        os.path.join(skill_dir, 'resources', filename),
        os.path.join(skill_dir, 'references', filename),
        os.path.join(skill_dir, filename),
        os.path.join(skill_dir, '..', filename),
        os.path.join(r'f:\ANTIGRAVITY PROJECT\43 AGENT SKILL VIET CODE SQL AMOS', filename),
        os.path.join(r'f:\ANTIGRAVITY PROJECT\43 AGENT SKILL VIET CODE SQL AMOS', 'resources', filename),
        os.path.join(r'f:\ANTIGRAVITY PROJECT\43 AGENT SKILL VIET CODE SQL AMOS', 'references', filename),
        os.path.join(r'C:\Users\vae03779\.gemini\config\plugins\vaeco-skills-plugin\skills\viet-code-sql-amos\resources', filename),
        os.path.join(r'C:\Users\vae03779\.gemini\config\plugins\vaeco-skills-plugin\skills\viet-code-sql-amos\references', filename)
    ]
    for c in candidates:
        if os.path.exists(c):
            return c
    return None

def search_table_sqlite(db_path, table_name, only_keys=False):
    """Truy vấn cấu trúc bảng qua SQLite DB cực nhanh."""
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()

    cur.execute("SELECT description FROM tables WHERE lower(table_name) = lower(?)", (table_name,))
    row = cur.fetchone()
    if not row:
        print(f"[-] Không tìm thấy bảng '{table_name}' trong Data Dictionary AMOS.")
        conn.close()
        return

    table_desc = row[0]
    
    if only_keys:
        cur.execute("""
            SELECT key_tag, column_name, data_type, description 
            FROM columns 
            WHERE lower(table_name) = lower(?) AND key_tag != ''
            ORDER BY id
        """, (table_name,))
    else:
        cur.execute("""
            SELECT key_tag, column_name, data_type, description 
            FROM columns 
            WHERE lower(table_name) = lower(?)
            ORDER BY id
        """, (table_name,))
    
    columns = cur.fetchall()
    conn.close()

    print("=" * 90)
    print(f"CẤU TRÚC BẢNG: {table_name} (Tổng số cột: {len(columns)}) [Tra cứu qua SQLite DB]")
    if table_desc:
        print(f"Mô tả bảng: {table_desc[:120]}")
    print("=" * 90)
    print(f"{'Key':5} | {'Tên Cột (Column Name)':32} | {'Kiểu (Type)':15} | {'Mô Tả / Ghi Chú'}")
    print("-" * 90)
    for col in columns:
        key_str = f"[{col[0]}]" if col[0] and not col[0].startswith('[') else (col[0] or "")
        print(f"{key_str:5} | {col[1]:32} | {col[2]:15} | {(col[3] or '')[:45]}")
    print("-" * 90)

def search_keyword_sqlite(db_path, keyword):
    """Tìm kiếm từ khóa tên bảng hoặc cột qua SQLite DB cực nhanh."""
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()

    # Tìm bảng
    cur.execute("SELECT table_name FROM tables WHERE lower(table_name) LIKE lower(?) ORDER BY table_name LIMIT 30", (f"%{keyword}%",))
    tables = [r[0] for r in cur.fetchall()]

    # Tìm cột
    cur.execute("""
        SELECT table_name, column_name, key_tag, data_type 
        FROM columns 
        WHERE lower(column_name) LIKE lower(?) 
        ORDER BY table_name, id 
        LIMIT 35
    """, (f"%{keyword}%",))
    columns = cur.fetchall()
    conn.close()

    print("=" * 90)
    print(f"KẾT QUẢ TÌM KIẾM TRONG AMOS DATA DICTIONARY CHO: '{keyword}' [SQLite DB]")
    print("=" * 90)

    if tables:
        print(f"\n[1] Bảng có tên chứa từ khóa ({len(tables)} bảng):")
        for t in tables[:25]:
            print(f"  • {t}")
        if len(tables) > 25:
            print(f"  ... và còn nhiều bảng khác.")

    if columns:
        print(f"\n[2] Cột có tên chứa từ khóa ({len(columns)} kết quả):")
        for tbl, col, key_tag, ctype in columns[:30]:
            k_str = f"[{key_tag}]" if key_tag and not key_tag.startswith('[') else (key_tag or "   ")
            print(f"  • {tbl:30} -> {col:25} {k_str:5} ({ctype})")
        if len(columns) > 30:
            print(f"  ... và còn nhiều cột khác.")

def search_vaeco_manual(manual_path, query):
    """Tìm kiếm phần mục và câu lệnh SQL trong VAECO Data Structure Manual."""
    if not manual_path or not os.path.exists(manual_path):
        print("[-] Không tìm thấy file cẩm nang vaeco_data_structure_manual.md.")
        return

    q = query.lower()
    with open(manual_path, 'r', encoding='utf-8') as f:
        content = f.read()

    sections = re.split(r'\n(?=#{1,2}\s+[^\n]+)', content)
    matched_sections = []

    for sec in sections:
        header_match = re.match(r'(#{1,2}\s+[^\n]+)', sec)
        header = header_match.group(1).strip() if header_match else "Mục chung"
        if 'MỤC LỤC CẨM NĂNG' in header:
            continue
        if q in sec.lower():
            matched_sections.append((header, sec.strip()))

    print("=" * 90)
    print(f"KẾT QUẢ TÌM TRONG VAECO DATA STRUCTURE MANUAL CHO: '{query}' ({len(matched_sections)} mục)")
    print("=" * 90)

    if not matched_sections:
        print("Không tìm thấy nội dung phù hợp. Thử tra từ khóa: 'taskcard', 'work package', 'flight leg', 'deferred defect', 'counter', 'rotable', 'effectivity'...")
        return

    for idx, (hdr, sec) in enumerate(matched_sections[:3]):
        print(f"\n>>> MỤC {idx+1}: {hdr}")
        print("-" * 90)
        lines = sec.splitlines()
        for line in lines[:55]:
            print(line)
        if len(lines) > 55:
            print(f"\n... [Còn tiếp {len(lines) - 55} dòng trong cẩm nang]")
        print("\n" + "=" * 90)

if __name__ == '__main__':
    db_file = find_resource_path('amos_schema.db')
    manual_file = find_resource_path('vaeco_data_structure_manual.md') or find_resource_path('Data_structure_VAECO.md')

    parser = argparse.ArgumentParser(description="Tra cứu AMOS Data Dictionary & VAECO Data Structure Guide")
    parser.add_argument('-t', '--table', help="Tên bảng cần xem chi tiết các cột (VD: wo_header, fl2_leg)")
    parser.add_argument('-k', '--keys', action='store_true', help="Chỉ hiển thị các cột là Khóa chính [P] hoặc Khóa ngoại [I]")
    parser.add_argument('-s', '--search', help="Từ khóa tìm kiếm trong tên bảng hoặc tên cột (VD: defect, intervalno_i)")
    parser.add_argument('-v', '--vaeco', help="Tra cứu logic nghiệp vụ và SQL mẫu từ VAECO Data Structure Manual (VD: defect, 'work package', counter)")

    args = parser.parse_args()

    if args.vaeco:
        search_vaeco_manual(manual_file, args.vaeco)
    elif args.table:
        if db_file:
            search_table_sqlite(db_file, args.table, only_keys=args.keys)
        else:
            print("[-] Lỗi: Không tìm thấy amos_schema.db.")
            sys.exit(1)
    elif args.search:
        if db_file:
            search_keyword_sqlite(db_file, args.search)
        else:
            print("[-] Lỗi: Không tìm thấy amos_schema.db.")
            sys.exit(1)
    else:
        parser.print_help()
