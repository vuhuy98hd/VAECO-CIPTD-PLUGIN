#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_schema_db.py - Chuyển đổi Database-Description CSV thành SQLite Database
Giúp tìm kiếm siêu tốc (< 5ms) và hoàn toàn không tốn token của LLM.
"""

import sqlite3
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

def build_db():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    resources_dir = os.path.abspath(os.path.join(script_dir, '..', 'resources'))
    csv_path = os.path.join(resources_dir, 'Database-Description26340304052026_0.csv')
    db_path = os.path.join(resources_dir, 'amos_schema.db')

    if not os.path.exists(csv_path):
        print(f"Error: Không tìm thấy file CSV tại {csv_path}")
        return

    print(f"Bắt đầu chuyển đổi: {csv_path} -> {db_path}")
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()

    cur.execute("DROP TABLE IF EXISTS tables")
    cur.execute("DROP TABLE IF EXISTS columns")

    cur.execute("""
    CREATE TABLE tables (
        table_name TEXT PRIMARY KEY,
        description TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE columns (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        table_name TEXT,
        column_name TEXT,
        key_tag TEXT,
        mime_type TEXT,
        data_type TEXT,
        description TEXT
    )
    """)

    current_table = None
    table_desc = ""
    col_batch = []

    with open(csv_path, 'r', encoding='latin-1', errors='ignore') as f:
        for line in f:
            if line.startswith('Table '):
                parts = line.split(',')
                tbl = parts[0].replace('Table ', '').strip()
                if ' ' not in tbl:
                    current_table = tbl
                    table_desc = ""
                    cur.execute("INSERT OR IGNORE INTO tables VALUES (?, ?)", (current_table, ''))
            elif current_table:
                parts = line.split(',')
                if len(parts) >= 4 and parts[0].strip() != 'Keys':
                    key_tag = parts[0].strip()
                    col_name = parts[1].strip()
                    mime = parts[2].strip() if len(parts) > 2 else ''
                    dtype = parts[3].strip() if len(parts) > 3 else ''
                    desc = ','.join(parts[4:]).strip().strip('"') if len(parts) > 4 else ''
                    col_batch.append((current_table, col_name, key_tag, mime, dtype, desc))
                    if len(col_batch) >= 5000:
                        cur.executemany("INSERT INTO columns (table_name, column_name, key_tag, mime_type, data_type, description) VALUES (?, ?, ?, ?, ?, ?)", col_batch)
                        col_batch = []
                elif len(parts) >= 1 and parts[0].strip() and parts[0].strip() != 'Keys' and not table_desc:
                    table_desc = parts[0].strip().strip('"')
                    cur.execute("UPDATE tables SET description = ? WHERE table_name = ?", (table_desc, current_table))

    if col_batch:
        cur.executemany("INSERT INTO columns (table_name, column_name, key_tag, mime_type, data_type, description) VALUES (?, ?, ?, ?, ?, ?)", col_batch)

    print("Đang tạo indexes...")
    cur.execute("CREATE INDEX idx_col_tbl ON columns(table_name)")
    cur.execute("CREATE INDEX idx_col_name ON columns(column_name)")

    conn.commit()

    cur.execute("SELECT COUNT(*) FROM tables")
    t_count = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM columns")
    c_count = cur.fetchone()[0]
    conn.close()

    db_size = os.path.getsize(db_path) / (1024 * 1024)
    print(f"Hoàn thành: {t_count} bảng, {c_count} cột.")
    print(f"Kích thước SQLite DB: {db_size:.2f} MB")

if __name__ == '__main__':
    build_db()
