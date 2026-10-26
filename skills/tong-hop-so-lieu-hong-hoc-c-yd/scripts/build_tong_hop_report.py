#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
build_tong_hop_report.py
========================
Xây dựng file báo cáo TONG HOP SO LIEU HONG HOC C YD tháng hoàn chỉnh.

Cấu trúc file đầu ra (giống mẫu):
  Sheet 1: Pivot!                   - 5 bảng pivot count WO theo AC TYPE × PHÂN KHOANG
                                      + 1 bảng cross-tab ADD TON DONG theo MUC DO CLDV
  Sheet 2: HUONG DAN TRIEN KHAI     - Hướng dẫn sử dụng
  Sheet 3: ADD TON DONG ITEM CLDV   - Tóm tắt C/YD từ ADD ITEM CLDV + pivot đầy đủ
  Sheet 4: data!ADD TON DONG        - 13 cột (đọc từ KET_QUA_PHAN_KHOANG)
  Sheet 5: Sheet1 (bản sao TON DONG) 
  Sheet 6: data!ADD PHAT SINH       - 13 cột
  Sheet 7: data!ADD CLOSE           - 13 cột
  Sheet 8: data!KPN CAB             - 13 cột
  Sheet 9: dada!FINDING NRC         - 13 cột
  Sheet 10: ADD ITEM CLDV           - 18 cột (từ Google Sheets state=open)

Inputs:
  - Thư mục KET_QUA_PHAN_KHOANG/ trong thư mục tháng (chứa 5 file đã xử lý)
  - Google Sheets MAIN1 (ADD ITEM CLDV)
  - Credentials: service_account.json ở thư mục root project
"""

import sys
import io
import os
import re
import json
import argparse
from pathlib import Path
from collections import defaultdict, OrderedDict
from datetime import datetime, date

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter

# --- Đường dẫn chuẩn ---
SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_DIR = SCRIPT_DIR.parent
REF_DIR     = PROJECT_DIR / "references"
CATALOG_PATH = REF_DIR / "code-catalog.md"

# Google Sheets config
GSHEET_ID       = "1h--7S7f4idpAiwg2Vsia-09dCJyeV0mZOC8K3rZ5gGY"
GSHEET_NAME     = "MAIN1"
CREDS_FILE      = PROJECT_DIR / "service_account.json"

# Thứ tự ưu tiên AC TYPE khi in pivot
AC_TYPE_ORDER = ["A320 NEO", "A320-K6", "A321 CEO", "A321 NEO", "A321 - K6",
                 "A350", "ATR72", "ATR72 - K6", "ATR72 - VASCO", "B787"]
KHOANG_ORDER  = ["COCKPIT", "KHOANG C", "KHOANG Y", "KHOANG YD"]

# Màu header
YELLOW = "FFFF00"
BLUE   = "1F4E79"
LIGHT_BLUE = "BDD7EE"
ORANGE = "FFC000"
GREEN  = "92D050"

# ─────────────────────────────────────────────────────────────────────────────
# PHẦN 1: ĐỌC DATA 13 CỘT TỪ FILE ĐÃ XỬ LÝ
# ─────────────────────────────────────────────────────────────────────────────

def read_processed_file(path: Path) -> tuple[list[str], list[list]]:
    """Đọc file đã format 13 cột, trả về (headers, rows)."""
    wb = openpyxl.load_workbook(path, data_only=True)
    ws = wb.active
    headers = [str(ws.cell(1, c).value or '').strip() for c in range(1, ws.max_column + 1)]
    rows = []
    for r in range(2, ws.max_row + 1):
        row = [ws.cell(r, c).value for c in range(1, ws.max_column + 1)]
        if any(v is not None for v in row):
            rows.append(row)
    wb.close()
    return headers, rows


def find_processed_file(folder: Path, keywords: list[str]) -> Path | None:
    """Tìm file trong thư mục theo từ khóa (không phân biệt hoa thường)."""
    kws = [k.upper() for k in keywords]
    for f in sorted(folder.glob("*.xlsx")):
        fname = f.name.upper()
        if all(k in fname for k in kws) and not fname.startswith("~$"):
            return f
    return None


# ─────────────────────────────────────────────────────────────────────────────
# PHẦN 2: FETCH ADD ITEM CLDV TỪ GOOGLE SHEETS
# ─────────────────────────────────────────────────────────────────────────────

def fetch_add_item_cldv(creds_file: Path, gsheet_id: str, sheet_name: str) -> tuple[list[str], list[list]]:
    """
    Kết nối Google Sheets qua Service Account, lấy sheet MAIN1, lọc state=open.
    Trả về (headers, rows).
    """
    try:
        import gspread
        from google.oauth2.service_account import Credentials

        scopes = [
            "https://www.googleapis.com/auth/spreadsheets.readonly",
            "https://www.googleapis.com/auth/drive.readonly"
        ]
        creds = Credentials.from_service_account_file(str(creds_file), scopes=scopes)
        gc = gspread.authorize(creds)
        sh = gc.open_by_key(gsheet_id)
        ws = sh.worksheet(sheet_name)
        all_data = ws.get_all_values()

        if not all_data:
            return [], []

        headers = all_data[0]
        # Tìm cột STATE (không phân biệt hoa thường)
        state_col = next(
            (i for i, h in enumerate(headers) if 'STATE' in str(h).upper()),
            None
        )
        if state_col is None:
            print("[Warning] Không tìm thấy cột STATE trong Google Sheets, lấy toàn bộ dữ liệu.")
            return headers, all_data[1:]

        # Lọc state = "open"
        filtered = [
            row for row in all_data[1:]
            if len(row) > state_col and str(row[state_col]).strip().lower() == 'open'
        ]
        print(f"[GSheets] Tổng dòng MAIN1: {len(all_data) - 1} | Lọc state=open: {len(filtered)} dòng")
        return headers, filtered

    except ImportError:
        print("[Error] Chưa cài gspread: pip install gspread")
        return [], []
    except FileNotFoundError:
        print(f"[Error] Không tìm thấy file credentials: {creds_file}")
        print("[Hướng dẫn] Tạo Service Account JSON và đặt vào thư mục project.")
        return [], []
    except Exception as e:
        print(f"[Error] Lỗi kết nối Google Sheets: {e}")
        return [], []


def load_cldv_data(folder: Path, creds_file: Path = None) -> tuple[list[str], list[list]]:
    """Ưu tiên đọc file ADD ITEM CLDV cục bộ trong folder tháng, nếu không có mới lấy từ Google Sheets."""
    for f in folder.glob("*.xlsx"):
        if "CLDV" in f.name.upper() and not f.name.startswith("~$") and "TONG HOP" not in f.name.upper():
            print(f"[Local CLDV] Phát hiện file CLDV cục bộ: {f.name}")
            wb = openpyxl.load_workbook(f, data_only=True)
            ws = wb.active
            headers = [str(ws.cell(1, c).value or '').strip() for c in range(1, ws.max_column + 1)]
            state_col = next((i for i, h in enumerate(headers) if 'STATE' in str(h).upper()), None)
            rows = []
            for r in range(2, ws.max_row + 1):
                row = [ws.cell(r, c).value for c in range(1, ws.max_column + 1)]
                if state_col is not None and len(row) > state_col:
                    if str(row[state_col] or '').strip().lower() != 'open':
                        continue
                if any(v is not None for v in row):
                    rows.append(row)
            wb.close()
            print(f"[Local CLDV] Đã nạp {len(rows)} dòng trạng thái 'open' từ file cục bộ.")
            return headers, rows

    creds = creds_file if creds_file else CREDS_FILE
    if creds and Path(creds).exists():
        print(f"[Google Sheets] Không thấy file CLDV cục bộ, đang kết nối lấy ADD ITEM CLDV (state=open)...")
        return fetch_add_item_cldv(creds, GSHEET_ID, GSHEET_NAME)

    print("[Warning] Không tìm thấy file ADD ITEM CLDV cục bộ và không có credentials Google Sheets.")
    return [], []



# ─────────────────────────────────────────────────────────────────────────────
# PHẦN 3: VLOOKUP KHOANG TỪ ADD TON DONG
# ─────────────────────────────────────────────────────────────────────────────

def build_khoang_lookup(ton_dong_rows: list[list], ton_dong_headers: list[str]) -> dict:
    """Tạo dict {wo_no_str: phan_khoang} từ sheet ADD TON DONG."""
    wo_idx     = next((i for i, h in enumerate(ton_dong_headers) if 'WO' in str(h).upper()), 0)
    khoang_idx = next((i for i, h in enumerate(ton_dong_headers) if 'KHOANG' in str(h).upper()), -1)
    if khoang_idx == -1:
        return {}
    lookup = {}
    for row in ton_dong_rows:
        if len(row) <= max(wo_idx, khoang_idx):
            continue
        wo_val = str(row[wo_idx] or '').strip()
        khoang_val = str(row[khoang_idx] or '').strip()
        if wo_val and khoang_val:
            lookup[wo_val] = khoang_val
    return lookup


def classify_khoang_fallback(description: str, code: str, ac_type: str) -> str:
    """Phân loại khoang dự phòng (đơn giản) khi không vlookup được."""
    text = f"{str(code or '')} {str(description or '')} {str(ac_type or '')}".upper()
    if any(k in text for k in ['COCKPIT', 'FLIGHT DECK', 'PILOT', 'CAPT', 'F/O', 'CKPT']):
        return 'COCKPIT'
    if 'KHOANG C' in text or 'C CLASS' in text or 'BUSINESS' in text:
        return 'KHOANG C'
    if 'KHOANG YD' in text or 'YD CLASS' in text or 'Y-D CLASS' in text:
        return 'KHOANG YD'
    return 'KHOANG Y'


# ─────────────────────────────────────────────────────────────────────────────
# PHẦN 4: TÍNH PIVOT (COUNT) ĐƠN GIẢN
# ─────────────────────────────────────────────────────────────────────────────

def compute_pivot_count(rows: list[list], headers: list[str]) -> dict:
    """
    Tính pivot: AC TYPE (rows) × PHÂN KHOANG (cols), metric = count WO.
    Trả về dict {ac_type: {khoang: count}}.
    """
    ac_idx = next((i for i, h in enumerate(headers) if 'AC TYPE' in str(h).upper()), 2)
    khoang_idx = next((i for i, h in enumerate(headers) if 'KHOANG' in str(h).upper() and 'PHAN' in str(h).upper()), -1)
    if khoang_idx == -1:
        khoang_idx = next((i for i, h in enumerate(headers) if 'KHOANG' in str(h).upper()), -1)
    if khoang_idx == -1:
        return {}

    pivot = defaultdict(lambda: defaultdict(int))
    for row in rows:
        if len(row) <= max(ac_idx, khoang_idx):
            continue
        ac = str(row[ac_idx] or '').strip()
        khoang = str(row[khoang_idx] or '').strip()
        if not ac or not khoang:
            continue
        # Chuẩn hóa AC TYPE (A321 NEO -> A321 NEO, etc.)
        ac = normalize_ac_type(ac)
        pivot[ac][khoang] += 1
    return dict(pivot)


def compute_pivot_cldv(cldv_rows: list[list], cldv_headers: list[str]) -> dict:
    """
    Tính pivot ADD ITEM CLDV: AC TYPE × PHÂN KHOANG × MUC DO ANH HUONG
    metric = count WO, sum SỐ LƯỢNG.
    Trả về dict {ac_type: {khoang: {muc_do: {'count': int, 'sum_sl': int}}}}.
    """
    ac_idx    = next((i for i, h in enumerate(cldv_headers) if 'AC TYPE' in str(h).upper()), 3)
    khoang_idx= next((i for i, h in enumerate(cldv_headers) if 'KHOANG' in str(h).upper()), -1)
    muc_do_idx= next((i for i, h in enumerate(cldv_headers) if 'ANH HUONG' in str(h).upper() or 'ẢNH HƯỞNG' in str(h).upper()), 7)
    sl_idx    = next((i for i, h in enumerate(cldv_headers) if 'LƯỢNG' in str(h).upper() or 'LUONG' in str(h).upper()), 11)

    pivot = defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: {'count': 0, 'sum_sl': 0})))
    for row in cldv_rows:
        max_idx = max(ac_idx, khoang_idx, muc_do_idx, sl_idx)
        if len(row) <= max_idx:
            continue
        ac = normalize_ac_type(str(row[ac_idx] if len(row) > ac_idx else '').strip())
        khoang = str(row[khoang_idx] if len(row) > khoang_idx and khoang_idx >= 0 else '').strip()
        muc_do = str(row[muc_do_idx] if len(row) > muc_do_idx else '').strip()
        try:
            sl = int(float(str(row[sl_idx] if len(row) > sl_idx else 0) or 0))
        except Exception:
            sl = 0
        if not ac:
            continue

        # Chuẩn hóa mức độ ảnh hưởng
        if 'KHÔNG' in muc_do.upper() or 'KHONG' in muc_do.upper():
            muc_do_key = 'Không ảnh hưởng CLDV'
        elif 'ẢNH HƯỞNG' in muc_do.upper() or 'ANH HUONG' in muc_do.upper():
            muc_do_key = 'Ảnh hưởng CLDV'
        else:
            muc_do_key = 'Không đánh Code'

        pivot[ac][khoang][muc_do_key]['count'] += 1
        pivot[ac][khoang][muc_do_key]['sum_sl'] += sl

    return dict(pivot)


def normalize_ac_type(ac: str) -> str:
    """Chuẩn hóa tên AC Type (A321 NEO vs A321NEO, v.v.)."""
    ac = ac.strip().upper()
    # Mapping các biến thể
    if re.match(r'A321.*NEO', ac):
        return 'A321 NEO'
    if re.match(r'A321.*CEO', ac):
        return 'A321 CEO'
    if re.match(r'A320.*NEO', ac):
        return 'A320 NEO'
    if 'A350' in ac:
        return 'A350'
    if 'B787' in ac:
        return 'B787'
    if 'ATR' in ac:
        if 'VASCO' in ac:
            return 'ATR72 - VASCO'
        if 'K6' in ac:
            return 'ATR72 - K6'
        return 'ATR72'
    return ac


# ─────────────────────────────────────────────────────────────────────────────
# PHẦN 5: GHI SHEET HELPERS
# ─────────────────────────────────────────────────────────────────────────────

def hdr_font(bold=True, size=11, color="000000", italic=False):
    return Font(name="Calibri", bold=bold, size=size, color=color, italic=italic)


def cell_align(h="center", v="center", wrap=True):
    return Alignment(horizontal=h, vertical=v, wrap_text=wrap)


def fill(hex_color: str) -> PatternFill:
    return PatternFill(fill_type="solid", fgColor=hex_color)


def thin_border():
    s = Side(style="thin")
    return Border(left=s, right=s, top=s, bottom=s)


def write_data_sheet(wb: openpyxl.Workbook, sheet_name: str,
                     headers: list[str], rows: list[list],
                     freeze_pane="A2"):
    """Ghi sheet data 13 cột với styling giống file mẫu."""
    ws = wb.create_sheet(sheet_name)

    # Header row
    for ci, h in enumerate(headers, 1):
        c = ws.cell(1, ci, h)
        c.font = hdr_font(bold=True, color="FFFFFF")
        c.alignment = cell_align()
        c.fill = fill("1F4E79")

    ws.row_dimensions[1].height = 27

    # Data rows
    center_cols = {4, 5, 6, 10, 11, 12, 13}  # Open Date, Class, ADD Code, CODE, PA, PL, KHOANG
    for ri, row in enumerate(rows, 2):
        ws.row_dimensions[ri].height = 60
        for ci, val in enumerate(row, 1):
            cell = ws.cell(ri, ci)
            if isinstance(val, datetime):
                cell.value = val
                cell.number_format = "DD/MM/YYYY"
            else:
                cell.value = val
            cell.font = hdr_font(bold=False)
            cell.alignment = cell_align("center" if ci in center_cols else "left")

    # Column widths (match mẫu)
    widths = {1: 11, 2: 13, 3: 13, 4: 14, 5: 10, 6: 12,
              7: 20, 8: 38, 9: 35, 10: 20, 11: 18, 12: 18, 13: 16}
    for col, w in widths.items():
        ws.column_dimensions[get_column_letter(col)].width = w

    # AutoFilter & Freeze
    if rows:
        ws.auto_filter.ref = f"A1:{get_column_letter(len(headers))}{len(rows)+1}"
    if freeze_pane:
        ws.freeze_panes = freeze_pane

    ws.sheet_view.zoomScale = 75
    return ws


def write_mini_pivot(ws, start_row: int, start_col: int,
                     title: str, period_label: str,
                     pivot_data: dict, col_order: list[str] = None):
    """
    Ghi 1 mini pivot table (count WO by AC TYPE × KHOANG) vào worksheet.
    Trả về row sau khi xong.
    """
    col_order = col_order or KHOANG_ORDER
    # Title row
    tc = ws.cell(start_row, start_col, title)
    tc.font = hdr_font(bold=True, size=11, color="000000")
    tc.fill = fill(YELLOW)

    ws.cell(start_row + 1, start_col, period_label).font = hdr_font(bold=False, size=10, italic=True)

    # Header: Count of Wo No | Column Labels
    ws.cell(start_row + 2, start_col, "Count of Wo No").font = hdr_font(bold=True)
    ws.cell(start_row + 2, start_col + 1, "Column Labels").font = hdr_font(bold=True)

    # Row label + col headers
    hdr_row = start_row + 3
    ws.cell(hdr_row, start_col, "Row Labels").font = hdr_font(bold=True, color="FFFFFF")
    ws.cell(hdr_row, start_col).fill = fill(BLUE)
    ws.cell(hdr_row, start_col).alignment = cell_align()

    active_cols = [k for k in col_order if any(k in (pivot_data.get(ac, {})) for ac in pivot_data)]
    # Ensure Grand Total col
    for ci, k in enumerate(active_cols, 1):
        c = ws.cell(hdr_row, start_col + ci, k)
        c.font = hdr_font(bold=True, color="FFFFFF")
        c.fill = fill(BLUE)
        c.alignment = cell_align()
    grand_total_ci = len(active_cols) + 1
    c = ws.cell(hdr_row, start_col + grand_total_ci, "Grand Total")
    c.font = hdr_font(bold=True, color="FFFFFF")
    c.fill = fill(BLUE)
    c.alignment = cell_align()

    # Sort AC types
    sorted_acs = sorted(pivot_data.keys(),
                        key=lambda x: AC_TYPE_ORDER.index(x) if x in AC_TYPE_ORDER else 99)

    data_row = hdr_row + 1
    grand_row_totals = defaultdict(int)

    for ac in sorted_acs:
        khoang_counts = pivot_data[ac]
        row_total = sum(khoang_counts.values())
        ws.cell(data_row, start_col, ac).font = hdr_font(bold=False)
        ws.cell(data_row, start_col).alignment = cell_align("left")
        for ci, k in enumerate(active_cols, 1):
            v = khoang_counts.get(k, 0) or None
            ws.cell(data_row, start_col + ci, v)
            grand_row_totals[k] += (v or 0)
        ws.cell(data_row, start_col + grand_total_ci, row_total)
        data_row += 1

    # Grand Total row
    gt_row = data_row
    c = ws.cell(gt_row, start_col, "Grand Total")
    c.font = hdr_font(bold=True, color="FFFFFF")
    c.fill = fill(BLUE)
    for ci, k in enumerate(active_cols, 1):
        v = grand_row_totals[k] or None
        c2 = ws.cell(gt_row, start_col + ci, v)
        c2.font = hdr_font(bold=True, color="FFFFFF")
        c2.fill = fill(BLUE)
    total_all = sum(grand_row_totals.values())
    c3 = ws.cell(gt_row, start_col + grand_total_ci, total_all)
    c3.font = hdr_font(bold=True, color="FFFFFF")
    c3.fill = fill(BLUE)

    return gt_row + 2  # next free row after gap


# ─────────────────────────────────────────────────────────────────────────────
# PHẦN 6: XÂY DỰNG CÁC SHEET CHÍNH
# ─────────────────────────────────────────────────────────────────────────────

def write_cldv_full_pivot(ws, start_row: int, cldv_headers: list[str], cldv_rows: list[list]) -> int:
    """
    Ghi bảng pivot đầy đủ từ ADD ITEM CLDV (AC Type × Khoang × Mức độ CLDV).
    Cấu trúc khớp hoàn toàn file mẫu TONG_HOP_MAU.xlsx:
      - 2 hàng tiêu đề (Nhóm mức độ & Count of WO / Sum of SỐ LƯỢNG)
      - Nhóm theo họ tàu (A320, A321, A350, B787) có dòng tổng họ tàu
      - Các dòng chi tiết khoang (COCKPIT, KHOANG C, KHOANG Y, KHOANG YD)
      - Dòng Grand Total
    """
    if not cldv_rows or not cldv_headers:
        return start_row

    ws.cell(start_row, 2, "Column Labels").font = hdr_font(bold=True)

    r1 = start_row + 1
    r2 = start_row + 2

    # Row 1 header (Nhóm mức độ)
    col_groups = [
        ("Ảnh hưởng CLDV", 2, 3),
        ("Không ảnh hưởng CLDV", 4, 5),
        ("Không đánh Code", 6, 7),
    ]
    for grp, cnt_c, sl_c in col_groups:
        c = ws.cell(r1, cnt_c, grp)
        c.font = hdr_font(bold=True, color="FFFFFF")
        c.fill = fill(BLUE)
        c.alignment = cell_align()
        c2 = ws.cell(r1, sl_c, "")
        c2.fill = fill(BLUE)

    c_tot_cnt = ws.cell(r1, 8, "Total Count of WO")
    c_tot_cnt.font = hdr_font(bold=True, color="FFFFFF")
    c_tot_cnt.fill = fill(BLUE)
    c_tot_cnt.alignment = cell_align()

    c_tot_sl = ws.cell(r1, 9, "Total Sum of SỐ LƯỢNG")
    c_tot_sl.font = hdr_font(bold=True, color="FFFFFF")
    c_tot_sl.fill = fill(BLUE)
    c_tot_sl.alignment = cell_align()

    # Row 2 header (Sub-headers)
    ws.cell(r2, 1, "Row Labels").font = hdr_font(bold=True, color="FFFFFF")
    ws.cell(r2, 1).fill = fill(BLUE)
    ws.cell(r2, 1).alignment = cell_align()

    col_map = {}
    for grp, cnt_c, sl_c in col_groups:
        c1 = ws.cell(r2, cnt_c, "Count of WO")
        c1.font = hdr_font(bold=True, color="FFFFFF")
        c1.fill = fill(BLUE)
        c1.alignment = cell_align()

        c2 = ws.cell(r2, sl_c, "Sum of SỐ LƯỢNG")
        c2.font = hdr_font(bold=True, color="FFFFFF")
        c2.fill = fill(BLUE)
        c2.alignment = cell_align()

        col_map[grp] = (cnt_c, sl_c)

    ws.cell(r2, 8).fill = fill(BLUE)
    ws.cell(r2, 9).fill = fill(BLUE)

    cldv_pivot = compute_pivot_cldv(cldv_rows, cldv_headers)

    def ac_sort_key(x):
        ux = x.upper()
        if 'A320' in ux: return (1, ux)
        if 'A321' in ux: return (2, ux)
        if 'A350' in ux: return (3, ux)
        if 'B787' in ux: return (4, ux)
        return (5, ux)

    sorted_acs = sorted(cldv_pivot.keys(), key=ac_sort_key)

    data_r = r2 + 1
    grand_totals = defaultdict(lambda: {'count': 0, 'sum_sl': 0})

    for ac in sorted_acs:
        khoang_data = cldv_pivot[ac]

        # Tính tổng hợp cho dòng đề mục Họ tàu
        ac_totals = defaultdict(lambda: {'count': 0, 'sum_sl': 0})
        for khoang in KHOANG_ORDER:
            if khoang in khoang_data:
                for grp, (cc, sc) in col_map.items():
                    v = khoang_data[khoang].get(grp, {'count': 0, 'sum_sl': 0})
                    ac_totals[grp]['count'] += v['count']
                    ac_totals[grp]['sum_sl'] += v['sum_sl']

        c = ws.cell(data_r, 1, ac)
        c.font = hdr_font(bold=True)
        c.fill = fill(LIGHT_BLUE)

        ac_tot_count = 0
        ac_tot_sl = 0
        for grp, (cc, sc) in col_map.items():
            cnt = ac_totals[grp]['count']
            sl = ac_totals[grp]['sum_sl']
            ws.cell(data_r, cc, cnt if cnt else None).font = hdr_font(bold=True)
            ws.cell(data_r, sc, sl if sl else None).font = hdr_font(bold=True)
            ac_tot_count += cnt
            ac_tot_sl += sl
        ws.cell(data_r, 8, ac_tot_count if ac_tot_count else None).font = hdr_font(bold=True)
        ws.cell(data_r, 9, ac_tot_sl if ac_tot_sl else None).font = hdr_font(bold=True)
        data_r += 1

        # Các dòng khoang con
        for khoang in KHOANG_ORDER:
            if khoang not in khoang_data:
                continue
            ws.cell(data_r, 1, khoang).font = hdr_font(bold=False)
            ws.cell(data_r, 1).alignment = cell_align("left")

            row_total_count = 0
            row_total_sl    = 0

            for grp, (cc, sc) in col_map.items():
                v = khoang_data[khoang].get(grp, {'count': 0, 'sum_sl': 0})
                cnt = v['count']
                sl  = v['sum_sl']
                ws.cell(data_r, cc, cnt if cnt else None)
                ws.cell(data_r, sc, sl if sl else None)
                row_total_count += cnt
                row_total_sl    += sl
                grand_totals[grp]['count'] += cnt
                grand_totals[grp]['sum_sl'] += sl

            ws.cell(data_r, 8, row_total_count if row_total_count else None)
            ws.cell(data_r, 9, row_total_sl    if row_total_sl    else None)
            data_r += 1

    # Dòng Grand Total
    c = ws.cell(data_r, 1, "Grand Total")
    c.font = hdr_font(bold=True, color="FFFFFF")
    c.fill = fill(BLUE)
    gt_count = 0
    gt_sl    = 0
    for grp, (cc, sc) in col_map.items():
        v = grand_totals[grp]
        c1 = ws.cell(data_r, cc, v['count'] if v['count'] else None)
        c1.font = hdr_font(bold=True, color="FFFFFF")
        c1.fill = fill(BLUE)
        c2 = ws.cell(data_r, sc, v['sum_sl'] if v['sum_sl'] else None)
        c2.font = hdr_font(bold=True, color="FFFFFF")
        c2.fill = fill(BLUE)
        gt_count += v['count']
        gt_sl    += v['sum_sl']

    c_gt_cnt = ws.cell(data_r, 8, gt_count)
    c_gt_cnt.font = hdr_font(bold=True, color="FFFFFF")
    c_gt_cnt.fill = fill(BLUE)

    c_gt_sl = ws.cell(data_r, 9, gt_sl)
    c_gt_sl.font = hdr_font(bold=True, color="FFFFFF")
    c_gt_sl.fill = fill(BLUE)

    # Đặt độ rộng cột
    ws.column_dimensions['A'].width = 22
    for col in range(2, 10):
        ws.column_dimensions[get_column_letter(col)].width = 16

    return data_r + 2


def build_pivot_sheet(wb: openpyxl.Workbook,
                      ton_dong: tuple, phat_sinh: tuple, close: tuple,
                      kpn: tuple, finding: tuple,
                      period_label: str,
                      cldv_headers: list = None, cldv_rows: list = None):
    """Xây dựng sheet Pivot! với bảng CLDV pivot và 5 mini pivot tables."""
    ws = wb.create_sheet("Pivot!")
    ws.sheet_view.zoomScale = 80

    # Tiêu đề
    ws.cell(1, 1, f"*Dữ liệu cập nhật {period_label}").font = hdr_font(bold=True, italic=True)

    # PHẦN 1: Pivot từ ADD ITEM CLDV (Row 3 đến Row 26)
    if cldv_rows and cldv_headers:
        next_r = write_cldv_full_pivot(ws, 3, cldv_headers, cldv_rows)
        current_row = max(29, next_r)
    else:
        current_row = 29

    # PHẦN 2: 5 mini pivot từ 5 data sheet (bắt đầu từ row 29 theo mẫu)
    datasets = [
        ("ADD TON DONG",  ton_dong),
        ("ADD PHAT SINH", phat_sinh),
        ("ADD CLOSE",     close),
        ("KPN CAB",       kpn),
        ("FINDING NRC",   finding),
    ]

    for title, (headers, rows) in datasets:
        if not rows:
            print(f"[Warning] Không có dữ liệu cho {title}, bỏ qua.")
            current_row += 12
            continue
        pivot = compute_pivot_count(rows, headers)
        current_row = write_mini_pivot(
            ws, current_row, 1,
            title, f"*Khoảng thời gian {period_label}",
            pivot
        )

    return ws


def build_add_item_cldv_sheet(wb: openpyxl.Workbook,
                               cldv_headers: list[str], cldv_rows: list[list]):
    """Ghi sheet ADD ITEM CLDV (18 cột: 17 cột gốc + cột KHOANG)."""
    ws = wb.create_sheet("ADD ITEM CLDV ")

    if not cldv_headers:
        ws.cell(1, 1, "[Không có dữ liệu ADD ITEM CLDV]")
        return ws

    for ci, h in enumerate(cldv_headers, 1):
        c = ws.cell(1, ci, h)
        c.font = hdr_font(bold=True, color="FFFFFF")
        c.alignment = cell_align()
        c.fill = fill(BLUE)
    ws.row_dimensions[1].height = 27

    for ri, row in enumerate(cldv_rows, 2):
        ws.row_dimensions[ri].height = 50
        for ci, val in enumerate(row, 1):
            if ci > len(cldv_headers):
                break
            cell = ws.cell(ri, ci, val if val != '' else None)
            cell.font = hdr_font(bold=False)
            cell.alignment = cell_align("left")

    ws.auto_filter.ref = f"A1:{get_column_letter(len(cldv_headers))}1"
    ws.freeze_panes = "A2"
    ws.sheet_view.zoomScale = 75
    return ws


def build_add_ton_dong_item_cldv_sheet(wb: openpyxl.Workbook,
                                        cldv_headers: list[str], cldv_rows: list[list],
                                        period_label: str):
    """
    Sheet ADD TON DONG ITEM CLDV:
    - Phần 1 (rows 1-10): Tóm tắt KHOANG C/YD từ ADD ITEM CLDV
    - Phần 2 (rows 16+): Pivot đầy đủ AC TYPE × KHOANG × MUC DO CLDV
    """
    ws = wb.create_sheet("ADD TON DONG ITEM CLDV")
    ws.sheet_view.zoomScale = 80

    ws.cell(1, 1, f"*Khoảng thời gian {period_label}").font = hdr_font(bold=True, italic=True)
    ws.cell(2, 1, "")
    ws.cell(3, 1, "HỎNG HÓC TỒN ĐỌNG KHOANG C/YD").font = hdr_font(bold=True, size=12)

    # Header bảng tóm tắt
    summary_headers = ["AC TYPE", "KHOANG", "ADD Ảnh hưởng CLDV", "Item ảnh hưởng CLDV",
                        "ADD Không ảnh hưởng CLDV"]
    for ci, h in enumerate(summary_headers, 1):
        c = ws.cell(4, ci, h)
        c.font = hdr_font(bold=True, color="FFFFFF")
        c.fill = fill(BLUE)
        c.alignment = cell_align()

    if not cldv_rows or not cldv_headers:
        ws.cell(5, 1, "[Chưa có dữ liệu ADD ITEM CLDV]")
    else:
        # Tính từ ADD ITEM CLDV: chỉ lấy KHOANG C và KHOANG YD
        cldv_pivot = compute_pivot_cldv(cldv_rows, cldv_headers)

        summary_data = []
        ac_order_summary = ["A321", "A350", "B787"]
        khoang_order_summary = ["KHOANG C", "KHOANG YD"]

        for ac_prefix in ac_order_summary:
            # Gộp theo khoang
            merged = defaultdict(lambda: defaultdict(lambda: {'count': 0, 'sum_sl': 0}))
            for ac_key, ac_data in cldv_pivot.items():
                if ac_key.upper().startswith(ac_prefix.upper()):
                    for khoang, muc_data in ac_data.items():
                        for muc, vals in muc_data.items():
                            merged[khoang][muc]['count'] += vals['count']
                            merged[khoang][muc]['sum_sl'] += vals['sum_sl']

            first_ac = True
            for khoang in khoang_order_summary:
                if khoang not in merged:
                    continue
                muc_data = merged[khoang]
                anh_huong_count   = muc_data.get('Ảnh hưởng CLDV', {}).get('count', 0)
                anh_huong_sl      = muc_data.get('Ảnh hưởng CLDV', {}).get('sum_sl', 0)
                khong_anh_count   = muc_data.get('Không ảnh hưởng CLDV', {}).get('count', 0)
                summary_data.append({
                    'ac': ac_prefix if first_ac else '',
                    'khoang': khoang,
                    'anh_huong_add': anh_huong_count,
                    'anh_huong_item': anh_huong_sl,
                    'khong_anh_huong': khong_anh_count,
                })
                first_ac = False

        for ri, row_d in enumerate(summary_data, 5):
            ws.cell(ri, 1, row_d['ac']).font = hdr_font(bold=True if row_d['ac'] else False)
            ws.cell(ri, 2, row_d['khoang'])
            ws.cell(ri, 3, row_d['anh_huong_add'] or None)
            ws.cell(ri, 4, row_d['anh_huong_item'] or None)
            ws.cell(ri, 5, row_d['khong_anh_huong'] or None)
            ws.row_dimensions[ri].height = 18

    # ─── Phần 2: Pivot đầy đủ tại Row 16 ───
    if cldv_rows and cldv_headers:
        write_cldv_full_pivot(ws, 16, cldv_headers, cldv_rows)

    return ws



def build_huong_dan_sheet(wb: openpyxl.Workbook):
    ws = wb.create_sheet("HUONG DAN TRIEN KHAI")
    steps = [
        ("Bước 1", "Tải các file Excel thô từ AMOS (ADD CLOSED, ADD PHAT SINH, ADD TON DONG, FINDING NRC, KPN CAB) vào thư mục tháng."),
        ("Bước 2", "Chạy Chay_Pipeline.bat (hoặc scripts/run_pipeline.py) để format 12 cột + thêm cột PHÂN KHOANG. Kết quả lưu vào KET_QUA_PHAN_KHOANG/."),
        ("Bước 3", "Chạy scripts/build_tong_hop_report.py để tạo file báo cáo tổng hợp cuối cùng (tự động lấy ADD ITEM CLDV từ Google Sheets)."),
        ("Lưu ý",  "Đảm bảo file service_account.json đã được đặt đúng thư mục và đã được share Google Sheets với email Service Account."),
    ]
    for ri, (step, desc) in enumerate(steps, 1):
        ws.cell(ri, 1, step).font = hdr_font(bold=True)
        ws.cell(ri, 2, desc)
        ws.column_dimensions['A'].width = 12
        ws.column_dimensions['B'].width = 90
    return ws


# ─────────────────────────────────────────────────────────────────────────────
# PHẦN 7: MAIN PIPELINE
# ─────────────────────────────────────────────────────────────────────────────

def build_report(input_folder: str, creds_file: str = None, output_path: str = None):
    folder = Path(input_folder).resolve()
    processed_dir = folder / "KET_QUA_PHAN_KHOANG"

    if not processed_dir.exists():
        print(f"[Error] Không tìm thấy thư mục KET_QUA_PHAN_KHOANG tại: {folder}")
        print("[Hướng dẫn] Hãy chạy run_pipeline.py trước để tạo dữ liệu đã format.")
        return None

    print("=" * 70)
    print("XÂY DỰNG BÁO CÁO TỔNG HỢP SỐ LIỆU HỎNG HÓC C & YD")
    print("=" * 70)

    # ── Đọc 5 data files ──
    file_map = {
        "ton_dong":  (["ADD", "TON"],   "data!ADD TON DONG "),
        "phat_sinh": (["ADD", "PHAT"],  "data!ADD PHAT SINH"),
        "close":     (["ADD", "CLOSE"], "data!ADD CLOSE"),
        "kpn":       (["KPN"],          "data!KPN CAB"),
        "finding":   (["FINDING"],      "dada!FINDING NRC"),
    }

    data = {}
    for key, (keywords, sheet_name) in file_map.items():
        f = find_processed_file(processed_dir, keywords)
        if f:
            headers, rows = read_processed_file(f)
            data[key] = (headers, rows, sheet_name)
            print(f"  [OK] {key}: {f.name} → {len(rows)} dòng")
        else:
            data[key] = ([], [], sheet_name)
            print(f"  [!] Không tìm thấy file cho: {keywords}")

    # ── Lấy ADD ITEM CLDV (ưu tiên file cục bộ trong folder, sau đó Google Sheets) ──
    creds = Path(creds_file) if creds_file else CREDS_FILE
    cldv_headers, cldv_rows = load_cldv_data(folder, creds)

    # ── VLOOKUP KHOANG cho CLDV ──
    ton_dong_headers, ton_dong_rows = data["ton_dong"][0], data["ton_dong"][1]
    khoang_lookup = build_khoang_lookup(ton_dong_rows, ton_dong_headers)

    if cldv_rows and cldv_headers:
        wo_idx_cldv = next((i for i, h in enumerate(cldv_headers) if 'WO' in str(h).upper()), 0)
        ac_idx_cldv = next((i for i, h in enumerate(cldv_headers) if 'AC TYPE' in str(h).upper()), 3)
        desc_idx_cldv = next((i for i, h in enumerate(cldv_headers) if 'DESC' in str(h).upper()), 5)
        code_idx_cldv = next((i for i, h in enumerate(cldv_headers) if 'CODE' in str(h).upper()), 6)

        # Tìm hoặc thêm cột KHOANG
        khoang_col_idx = next((i for i, h in enumerate(cldv_headers) if 'KHOANG' in str(h).upper()), -1)
        if khoang_col_idx == -1:
            cldv_headers.append("KHOANG")
            khoang_col_idx = len(cldv_headers) - 1

        matched = unmatched = 0
        for row in cldv_rows:
            while len(row) <= khoang_col_idx:
                row.append('')
            wo = str(row[wo_idx_cldv] if len(row) > wo_idx_cldv else '').strip()
            khoang = khoang_lookup.get(wo, '')
            if khoang:
                matched += 1
            else:
                ac_type = str(row[ac_idx_cldv] if len(row) > ac_idx_cldv else '').strip()
                desc    = str(row[desc_idx_cldv] if len(row) > desc_idx_cldv else '').strip()
                code    = str(row[code_idx_cldv] if len(row) > code_idx_cldv else '').strip()
                khoang  = classify_khoang_fallback(desc, code, ac_type)
                unmatched += 1
            row[khoang_col_idx] = khoang

        print(f"  VLOOKUP KHOANG: {matched} khớp từ ADD TON DONG, {unmatched} dùng auto-classify")

    # ── Xác định nhãn thời gian ──
    folder_name = folder.name.upper()
    date_match = re.findall(r'\d{2}', folder_name)
    if len(date_match) >= 4:
        period_label = f"{date_match[-4]}/{date_match[-3]} - {date_match[-2]}/{date_match[-1]}"
    elif 'T10' in folder_name:
        period_label = "01/10 - 26/10"
    elif re.search(r'T(\d+)', folder_name):
        m = re.search(r'T(\d+)', folder_name)
        period_label = f"Tháng {m.group(1)}"
    else:
        period_label = datetime.now().strftime("%d/%m/%Y")

    # ── Xác định tên file output ──
    if not output_path:
        out_name = f"TONG HOP SO LIEU HONG HOC C YD {period_label.replace('/', ' ').replace('-', 'den')} 26.xlsx"
        out_name = re.sub(r'\s+', ' ', out_name).strip()
        output_path = str(folder / out_name)

    # ── Tạo workbook ──
    wb = openpyxl.Workbook()
    wb.remove(wb.active)  # Remove default sheet

    print("\n[Building] Đang xây dựng các sheet báo cáo...")

    # 1. Pivot!
    build_pivot_sheet(
        wb,
        (data["ton_dong"][0], data["ton_dong"][1]),
        (data["phat_sinh"][0], data["phat_sinh"][1]),
        (data["close"][0], data["close"][1]),
        (data["kpn"][0], data["kpn"][1]),
        (data["finding"][0], data["finding"][1]),
        period_label,
        cldv_headers=cldv_headers,
        cldv_rows=cldv_rows
    )
    print("  [OK] Pivot! (Bảng CLDV pivot + 5 mini pivot tables)")

    # 2. HUONG DAN TRIEN KHAI
    build_huong_dan_sheet(wb)

    # 3. ADD TON DONG ITEM CLDV
    build_add_ton_dong_item_cldv_sheet(wb, cldv_headers, cldv_rows, period_label)
    print("  [OK] ADD TON DONG ITEM CLDV")

    # 4. data!ADD TON DONG
    h, rows, sname = data["ton_dong"]
    write_data_sheet(wb, sname, h, rows)
    print(f"  [OK] {sname} ({len(rows)} dòng)")

    # 5. Sheet1 (bản sao ADD TON DONG)
    write_data_sheet(wb, "Sheet1", h, rows)
    print(f"  [OK] Sheet1 (bản sao ADD TON DONG)")

    # 6. data!ADD PHAT SINH
    h, rows, sname = data["phat_sinh"]
    write_data_sheet(wb, sname, h, rows)
    print(f"  [OK] {sname} ({len(rows)} dòng)")

    # 7. data!ADD CLOSE
    h, rows, sname = data["close"]
    write_data_sheet(wb, sname, h, rows)
    print(f"  [OK] {sname} ({len(rows)} dòng)")

    # 8. data!KPN CAB
    h, rows, sname = data["kpn"]
    write_data_sheet(wb, sname, h, rows)
    print(f"  [OK] {sname} ({len(rows)} dòng)")

    # 9. dada!FINDING NRC
    h, rows, sname = data["finding"]
    write_data_sheet(wb, sname, h, rows)
    print(f"  [OK] {sname} ({len(rows)} dòng)")

    # 9. ADD ITEM CLDV
    build_add_item_cldv_sheet(wb, cldv_headers, cldv_rows)
    print(f"  [OK] ADD ITEM CLDV ({len(cldv_rows)} dòng)")

    # ── Lưu file ──
    wb.save(output_path)
    print("\n" + "=" * 70)
    print(f"[HOÀN TẤT] Báo cáo đã được lưu tại:")
    print(f"  {output_path}")
    print("=" * 70)
    return output_path


def main():
    parser = argparse.ArgumentParser(description="Tạo báo cáo tổng hợp số liệu hỏng hóc C & YD theo tháng.")
    parser.add_argument("input", nargs="?", help="Đường dẫn thư mục tháng (chứa thư mục KET_QUA_PHAN_KHOANG/)")
    parser.add_argument("--creds", help="Đường dẫn file service_account.json")
    parser.add_argument("--output", help="Đường dẫn file Excel đầu ra")
    args = parser.parse_args()

    target = args.input
    if not target:
        try:
            import tkinter as tk
            from tkinter import filedialog
            root = tk.Tk()
            root.withdraw()
            root.attributes('-topmost', True)
            target = filedialog.askdirectory(title="Chọn thư mục tháng (chứa KET_QUA_PHAN_KHOANG/)")
            if not target:
                print("Đã hủy.")
                return
        except Exception as e:
            print(f"Không thể mở hộp thoại: {e}")
            return

    build_report(target, creds_file=args.creds, output_path=args.output)


if __name__ == "__main__":
    main()
