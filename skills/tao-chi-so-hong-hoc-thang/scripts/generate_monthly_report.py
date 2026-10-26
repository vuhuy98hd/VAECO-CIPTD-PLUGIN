"""
TỰ ĐỘNG HÓA TẠO FILE BÁO CÁO CHỈ SỐ HỎNG HÓC HÀNG THÁNG (CiTPD - VAECO)
=====================================================================
Skill độc lập (Self-contained Skill) - Đầy đủ scripts & references:
1. Chuẩn hóa 2 file thô AMOS (KPN CAB và FINDING NRC) qua format_add_report.
2. Phân loại tổ chuyên môn KPN bằng rules_config & classifier_engine -> Tính Hàng 7 (KPN trong tháng).
3. Đọc file ALL ADD.xlsx:
   - Tính Hàng 8 (ADD phát sinh trong tháng)
   - Tính Hàng 13 (Tồn đọng cuối tháng ADD open)
   - Tính Hàng 14 (ADD không ảnh hưởng CLDV)
   - Tính Hàng 16 (Hỏng hóc ảnh hưởng CLDV item)
4. Kế thừa số liệu:
   - Mặc định: Lấy Hàng 13, 14, 15, 16 từ file hiện tại điền vào Hàng 2, 3, 4, 5 (Đầu tháng mới).
   - Tùy chọn (--keep-beginning): Giữ nguyên Hàng 2, 3, 4, 5 của file gốc (khi chạy lại chính tháng đó).
   - Giữ nguyên số liệu Hàng 9 (Không đủ PTVT) để người dùng sửa tay sau.
5. Tạo công thức Excel tự động:
   - Hàng 6 (Phát sinh) = Hàng 7 + Hàng 8
   - Hàng 10 (Downtime) = Hàng 8 - Hàng 9
   - Hàng 11 (Nhân lực) = 0
   - Hàng 12 (Khắc phục) = Hàng 2 + Hàng 8 - Hàng 13
   - Hàng 15 (CLDV cuối tháng) = Hàng 13 - Hàng 14
   - Hàng 17 (Thay đổi ADD) = Hàng 13 - Hàng 2
   - Hàng 18 (Thay đổi item) = Hàng 16 - Hàng 5
   - Cột I (Tổng) = SUM(B:H)
6. Định dạng hoàn chỉnh 100% chuẩn mẫu:
   - Font Times New Roman 11, in đậm các tiêu đề và hàng chính
   - Màu chữ đỏ cho Hàng 5 và Hàng 16
   - Nền màu vàng (FFFFFF00) cho các hàng dữ liệu chính
   - Nền màu xanh cyan (FF00B0F0) cho Hàng 6 và Hàng 12
   - Viền nét vừa (medium border)
   - Căn giữa các số liệu, căn trái tiêu đề công việc, độ rộng và chiều cao hàng chuẩn.
"""

import os
import sys
import re
import argparse
from datetime import datetime
from collections import Counter
from pathlib import Path

# Fix console encoding on Windows
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# Đường dẫn tự động nhận diện
SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent if SCRIPT_DIR.name == "scripts" else SCRIPT_DIR
WORKSPACE_DIR = SKILL_DIR.parent if SKILL_DIR.name == "tao-chi-so-hong-hoc-thang" else SKILL_DIR

# Đưa các thư mục chứa module vào sys.path
for p in [SCRIPT_DIR, SKILL_DIR / "scripts", WORKSPACE_DIR, WORKSPACE_DIR / "phan-to-hong-hoc-kpn" / "scripts"]:
    if p.exists() and str(p) not in sys.path:
        sys.path.insert(0, str(p))

try:
    from format_add_report import format_add_file
except ImportError:
    format_add_file = None

try:
    from classifier_engine import load_config, classify_record
except ImportError:
    load_config = None
    classify_record = None


# 7 Tổ chuyên môn chuẩn theo thứ tự cột B -> H
TEAMS = [
    "Tổ ghế C và Yd",
    "Tổ ghế YFC",
    "Tổ IFEC",
    "Tổ Laminate",
    "Tổ Lav/Gal",
    "Tổ Rèm Thảm Vỏ ghế Da",
    "Tổ Other"
]

# Ánh xạ tên tổ phân loại KPN sang tên cột bảng báo cáo
KPN_TEAM_MAP = {
    "Tổ ghế C": "Tổ ghế C và Yd",
    "Tổ ghế Y": "Tổ ghế YFC",
    "Tổ IFE": "Tổ IFEC",
    "Tổ Laminate - Paint - Placard - Composite": "Tổ Laminate",
    "Tổ Galley - Lavatory": "Tổ Lav/Gal",
    "Tổ rèm - thảm - vỏ ghế - NTF - Da": "Tổ Rèm Thảm Vỏ ghế Da",
    "Tổ other": "Tổ Other"
}

# Ánh xạ tên tổ trong file ALL ADD.xlsx sang tên cột bảng báo cáo
ALL_ADD_TEAM_MAP = {
    "Tổ ghế C safran / C thường + YD": "Tổ ghế C và Yd",
    "Tổ ghế Y": "Tổ ghế YFC",
    "Tổ Ife": "Tổ IFEC",
    "Tổ Laminate paint placard composite": "Tổ Laminate",
    "Tổ Lavatory / Galley": "Tổ Lav/Gal",
    "Tổ rèm thảm vỏ ghế, chi tiết da": "Tổ Rèm Thảm Vỏ ghế Da",
    "Other": "Tổ Other"
}


def ensure_formatted(file_path: Path) -> Path:
    """Kiểm tra và chuẩn hóa file thô AMOS bằng format_add_report nếu chưa format."""
    if not file_path or not file_path.exists():
        raise FileNotFoundError(f"Không tìm thấy file: {file_path}")

    # Đọc nhanh kiểm tra xem đã format chưa (dòng 1 có 'Wo No' không)
    wb = openpyxl.load_workbook(file_path, read_only=True)
    ws = wb.active
    first_row = [str(cell.value or '').strip() for cell in next(ws.iter_rows())]
    wb.close()

    if "Wo No" in first_row and "AC Type " in first_row:
        print(f"[Info] File {file_path.name} đã ở dạng chuẩn hóa 12 cột.")
        return file_path

    # Nếu là file thô, kiểm tra xem đã có file '- sau format.xlsx' sẵn chưa
    formatted_path = file_path.parent / f"{file_path.stem} - sau format.xlsx"
    if formatted_path.exists() and formatted_path.stat().st_mtime >= file_path.stat().st_mtime:
        print(f"[Info] Sử dụng bản format có sẵn: {formatted_path.name}")
        return formatted_path

    print(f"[Format] Đang chạy format_add_report cho file thô: {file_path.name}...")
    if format_add_file is None:
        raise ImportError("Không tìm thấy hàm format_add_file từ format_add_report.py!")
    out_path = format_add_file(str(file_path), str(formatted_path))
    return Path(out_path)


def classify_kpn_file(formatted_file: Path, cfg: dict) -> Counter:
    """Phân loại dữ liệu KPN đã format về 7 tổ chuyên môn."""
    print(f"[Phân loại KPN] Đang phân tổ cho: {formatted_file.name}...")
    wb = openpyxl.load_workbook(formatted_file, data_only=True)
    ws = wb.active

    headers = [str(ws.cell(1, c).value or '').strip() for c in range(1, ws.max_column + 1)]
    counts = Counter()

    for r in range(2, ws.max_row + 1):
        rec = {headers[c - 1]: ws.cell(r, c).value for c in range(1, len(headers) + 1)}
        if not any(rec.values()):
            continue
        c_res = classify_record(cfg, rec)
        to_de_xuat = c_res.get("Tổ đề xuất", "")
        mapped_team = KPN_TEAM_MAP.get(to_de_xuat)
        if mapped_team:
            counts[mapped_team] += 1
        else:
            # Các trường hợp 'Cần rà soát thủ công' không đưa vào bảng tổ chính
            pass

    wb.close()
    return counts


def extract_all_add_data(all_add_file: Path, report_month: int, report_year: int) -> dict:
    """Trích xuất các chỉ số từ ALL ADD.xlsx: phát sinh, tồn đọng cuối tháng, item CLDV."""
    print(f"[ALL ADD] Đang đọc dữ liệu từ: {all_add_file.name}...")
    import pandas as pd

    if str(all_add_file).endswith(".csv"):
        df = pd.read_csv(all_add_file)
    else:
        df = pd.read_excel(all_add_file)

    # Chuẩn hóa tên cột (loại bỏ khoảng trắng thừa ở đầu/cuối)
    df.columns = df.columns.astype(str).str.strip()
    df["OPEN DATE"] = pd.to_datetime(df["OPEN DATE"], errors="coerce")

    # 1. Hàng 8: ADD phát sinh trong tháng
    oct_mask = (df["OPEN DATE"].dt.month == report_month) & (df["OPEN DATE"].dt.year == report_year)
    df_phat_sinh = df[oct_mask]
    phat_sinh_counts = Counter()
    for raw_team, count in df_phat_sinh["PHÂN TRÁCH NHIỆM TỔ (sơ bộ)"].value_counts().items():
        mapped = ALL_ADD_TEAM_MAP.get(raw_team, "Tổ Other")
        phat_sinh_counts[mapped] += count

    # 2. Hàng 13: Tồn đọng cuối tháng (ADD open)
    df_open = df[df["STATE"] == "open"]
    ton_dong_counts = Counter()
    for raw_team, count in df_open["PHÂN TRÁCH NHIỆM TỔ (sơ bộ)"].value_counts().items():
        mapped = ALL_ADD_TEAM_MAP.get(raw_team, "Tổ Other")
        ton_dong_counts[mapped] += count

    # 3. Hàng 14: ADD không ảnh hưởng CLDV (open và != 'Ảnh hưởng CLDV')
    df_open_no_cl = df_open[df_open["MUC DO ANH HUONG"] != "Ảnh hưởng CLDV"]
    no_cl_counts = Counter()
    for raw_team, count in df_open_no_cl["PHÂN TRÁCH NHIỆM TỔ (sơ bộ)"].value_counts().items():
        mapped = ALL_ADD_TEAM_MAP.get(raw_team, "Tổ Other")
        no_cl_counts[mapped] += count

    # 4. Hàng 16: Hỏng hóc ảnh hưởng CLDV cuối tháng (item) = sum(SỐ LƯỢNG) của ADD open ảnh hưởng CLDV
    df_open_cl = df_open[df_open["MUC DO ANH HUONG"] == "Ảnh hưởng CLDV"]
    item_cl_counts = Counter()
    for raw_team, grp in df_open_cl.groupby("PHÂN TRÁCH NHIỆM TỔ (sơ bộ)"):
        mapped = ALL_ADD_TEAM_MAP.get(raw_team, "Tổ Other")
        item_cl_counts[mapped] += int(grp["SỐ LƯỢNG"].fillna(0).sum())

    return {
        "phat_sinh": phat_sinh_counts,
        "ton_dong": ton_dong_counts,
        "no_cl": no_cl_counts,
        "item_cl": item_cl_counts
    }


def read_base_metrics_from_existing(existing_file: Path, keep_beginning: bool = False) -> dict:
    """Đọc dữ liệu từ file hiện tại:
    - Nếu keep_beginning=False (mặc định):
      Lấy hàng 13, 14, 15, 16 điền vào hàng 2, 3, 4, 5 (Đầu tháng mới).
    - Nếu keep_beginning=True:
      Giữ nguyên hàng 2, 3, 4, 5 của file gốc (dùng khi tái tạo lại chính tháng đó).
    - Luôn giữ nguyên số liệu hàng 9 (Không đủ PTVT).
    """
    print(f"[Kế thừa] Đang đọc chỉ số từ file hiện có: {existing_file.name} (keep_beginning={keep_beginning})...")
    wb = openpyxl.load_workbook(existing_file, data_only=True)
    ws = wb.active

    if keep_beginning:
        dau_thang_add = [ws.cell(2, c).value or 0 for c in range(2, 9)]
        dau_thang_no_cldv = [ws.cell(3, c).value or 0 for c in range(2, 9)]
        dau_thang_cldv = [ws.cell(4, c).value or 0 for c in range(2, 9)]
        dau_thang_item = [ws.cell(5, c).value or 0 for c in range(2, 9)]
    else:
        # Cột B đến H tương ứng chỉ số 0 đến 6 của TEAMS
        dau_thang_add = [ws.cell(13, c).value or 0 for c in range(2, 9)]
        dau_thang_no_cldv = [ws.cell(14, c).value or 0 for c in range(2, 9)]
        dau_thang_cldv = [ws.cell(15, c).value or 0 for c in range(2, 9)]
        dau_thang_item = [ws.cell(16, c).value or 0 for c in range(2, 9)]

    khong_du_ptvt = [ws.cell(9, c).value or 0 for c in range(2, 9)]

    wb.close()
    return {
        "dau_thang_add": dau_thang_add,
        "dau_thang_no_cldv": dau_thang_no_cldv,
        "dau_thang_cldv": dau_thang_cldv,
        "dau_thang_item": dau_thang_item,
        "khong_du_ptvt": khong_du_ptvt
    }


def build_monthly_excel(output_path: Path, kpn_counts: Counter, add_data: dict, base_data: dict):
    """Tạo file Excel chuẩn với 18 dòng, 9 cột, đầy đủ công thức và định dạng 100% khớp mẫu."""
    print(f"[Render] Đang tạo file Excel báo cáo: {output_path.name}...")
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Sheet1"

    # Định dạng
    font_header = Font(name="Times New Roman", size=11, bold=True, color="FF1F1F1F")
    font_bold = Font(name="Times New Roman", size=11, bold=True, color="FF1F1F1F")
    font_normal = Font(name="Times New Roman", size=11, bold=False, color="FF1F1F1F")
    font_red_bold = Font(name="Times New Roman", size=11, bold=True, color="FFFF0000")

    fill_yellow = PatternFill(start_color="FFFFFF00", end_color="FFFFFF00", fill_type="solid")
    fill_cyan = PatternFill(start_color="FF00B0F0", end_color="FF00B0F0", fill_type="solid")

    med_side = Side(style="medium", color="FF000000")
    table_border = Border(left=med_side, right=med_side, top=med_side, bottom=med_side)

    align_center = Alignment(horizontal="center", vertical="center", wrap_text=True)
    align_left = Alignment(horizontal="left", vertical="center", wrap_text=True)

    # 1. Hàng tiêu đề
    headers = ["Nội dung công việc"] + TEAMS + ["Tổng"]
    ws.append(headers)
    ws.row_dimensions[1].height = 43.5

    for c in range(1, 10):
        cell = ws.cell(1, c)
        cell.font = font_header
        cell.alignment = align_center
        cell.border = table_border

    # Cấu hình các dòng
    row_configs = [
        # (Row, Title, IsBold, IsRed, FillType)
        (2, "Hỏng hóc tồn đọng đầu tháng (ADD)", True, False, "yellow"),
        (3, "ADD không ảnh hưởng CLDV", False, False, "yellow"),
        (4, "ADD ảnh hưởng CLDV", False, False, "yellow"),
        (5, "Hỏng hóc ảnh hưởng CLDV đầu tháng (item)", True, True, "yellow"),
        (6, "Hỏng hóc phát sinh trong tháng", True, False, "cyan"),
        (7, "Hỏng hóc KPN trong tháng", True, False, "yellow"),
        (8, "ADD phát sinh trong tháng", True, False, "yellow"),
        (9, "Không đủ PTVT", False, False, None),
        (10, "Không đủ downtime", False, False, None),
        (11, "Không đủ nhân lực", False, False, None),
        (12, "ADD khắc phục trong tháng", True, False, "cyan"),
        (13, "Hỏng hóc tồn đọng cuối tháng (ADD)", True, False, "yellow"),
        (14, "ADD không ảnh hưởng CLDV", False, False, "yellow"),
        (15, "ADD ảnh hưởng CLDV", False, False, "yellow"),
        (16, "Hỏng hóc ảnh hưởng CLDV cuối tháng (item)", True, True, "yellow"),
        (17, "Thay đổi ADD", True, False, "yellow"),
        (18, "Thay đổi item CLDV ", True, False, "yellow")
    ]

    # Điền dữ liệu và công thức cho từng hàng (2 đến 18)
    for r_idx, title, is_bold, is_red, fill_type in row_configs:
        ws.cell(r_idx, 1).value = title
        ws.row_dimensions[r_idx].height = 29.25 if r_idx in (5, 16) else 15.75

        # Xác định giá trị cho các cột B -> H (2 -> 8)
        for t_idx, team in enumerate(TEAMS):
            col = t_idx + 2
            col_letter = get_column_letter(col)
            val = None

            if r_idx == 2:
                val = base_data["dau_thang_add"][t_idx]
            elif r_idx == 3:
                val = base_data["dau_thang_no_cldv"][t_idx]
            elif r_idx == 4:
                val = base_data["dau_thang_cldv"][t_idx]
            elif r_idx == 5:
                val = base_data["dau_thang_item"][t_idx]
            elif r_idx == 6:
                val = f"={col_letter}7+{col_letter}8"
            elif r_idx == 7:
                val = kpn_counts.get(team, 0)
            elif r_idx == 8:
                val = add_data["phat_sinh"].get(team, 0)
            elif r_idx == 9:
                val = base_data["khong_du_ptvt"][t_idx]
            elif r_idx == 10:
                val = f"={col_letter}8-{col_letter}9"
            elif r_idx == 11:
                val = 0
            elif r_idx == 12:
                val = f"={col_letter}2+{col_letter}8-{col_letter}13"
            elif r_idx == 13:
                val = add_data["ton_dong"].get(team, 0)
            elif r_idx == 14:
                val = add_data["no_cl"].get(team, 0)
            elif r_idx == 15:
                val = f"={col_letter}13-{col_letter}14"
            elif r_idx == 16:
                val = add_data["item_cl"].get(team, 0)
            elif r_idx == 17:
                val = f"={col_letter}13-{col_letter}2"
            elif r_idx == 18:
                val = f"={col_letter}16-{col_letter}5"

            cell = ws.cell(r_idx, col)
            cell.value = val

        # Cột I (Tổng)
        col_i = ws.cell(r_idx, 9)
        if r_idx == 6:
            col_i.value = "=I7+I8"
        elif r_idx == 10:
            col_i.value = "=SUM(B10:H10)"
        elif r_idx == 11:
            col_i.value = 0
        elif r_idx == 12:
            col_i.value = "=I2+I8-I13"
        elif r_idx == 15:
            col_i.value = "=SUM(B15:H15)"
        elif r_idx == 17:
            col_i.value = "=I13-I2"
        elif r_idx == 18:
            col_i.value = "=I16-I5"
        else:
            col_i.value = f"=SUM(B{r_idx}:H{r_idx})"

        # Định dạng cell trong dòng
        for c in range(1, 10):
            cell = ws.cell(r_idx, c)
            cell.border = table_border

            # Căn lề
            cell.alignment = align_left if c == 1 else align_center

            # Font
            if is_red:
                cell.font = font_red_bold
            elif is_bold or c == 9:
                cell.font = font_bold
            else:
                cell.font = font_normal

            # Nền màu (chỉ áp dụng từ cột 2 đến 9)
            if c >= 2:
                if fill_type == "yellow":
                    cell.fill = fill_yellow
                elif fill_type == "cyan":
                    cell.fill = fill_cyan

    # Độ rộng cột chuẩn
    col_widths = {
        "A": 40.57,
        "B": 10.57,
        "C": 13.0,
        "D": 13.0,
        "E": 13.0,
        "F": 13.0,
        "G": 13.0,
        "H": 13.0,
        "I": 13.0
    }
    for col_letter, w in col_widths.items():
        ws.column_dimensions[col_letter].width = w

    wb.save(output_path)
    print(f"[Thành công] Đã xuất file: {output_path.resolve()}")
    return output_path


def find_rules_config_path() -> Path:
    """Tìm file rules_config.json trong skill hoặc workspace."""
    candidates = [
        SKILL_DIR / "references" / "rules_config.json",
        SCRIPT_DIR / "rules_config.json",
        WORKSPACE_DIR / "phan-to-hong-hoc-kpn" / "references" / "rules_config.json"
    ]
    for p in candidates:
        if p.exists():
            return p
    raise FileNotFoundError("Không tìm thấy file rules_config.json!")


ALL_ADD_GSHEET_URL = "https://docs.google.com/spreadsheets/d/1h--7S7f4idpAiwg2Vsia-09dCJyeV0mZOC8K3rZ5gGY/export?format=csv&gid=148593767"


def fetch_all_add_from_gsheet(output_path: Path) -> Path:
    """Tải trực tiếp dữ liệu mới nhất từ Google Sheets (sheet MAIN1) về máy."""
    import pandas as pd
    print(f"[Google Sheets] Đang đồng bộ dữ liệu từ sheet MAIN1 trực tuyến...")
    df = pd.read_csv(ALL_ADD_GSHEET_URL)
    df.columns = df.columns.astype(str).str.strip()
    df.to_excel(output_path, index=False)
    print(f"[Google Sheets] Đã lưu thành công {len(df):,} dòng vào: {output_path.name}")
    return output_path


def check_all_inputs(
    workspace_dir: Path,
    kpn_file: Path = None,
    finding_file: Path = None,
    all_add_file: Path = None,
    prev_report_file: Path = None,
    sync_add: bool = False
) -> dict:
    """
    Kiểm tra toàn diện 4 file đầu vào bắt buộc:
    1. KPN CAB
    2. FINDING NRC
    3. ALL ADD
    4. File chỉ số kỳ trước (CHI SO HONG HOC)
    Trả về dict trạng thái chi tiết của từng file và cờ all_valid.
    """
    workspace_dir = Path(workspace_dir)
    items = {}

    # 1. KPN CAB
    if not kpn_file:
        cands = list(workspace_dir.glob("*KPN*.xlsx"))
        cands = [c for c in cands if not c.name.startswith("~") and "- phan loai" not in c.name]
        raw_cands = [c for c in cands if "- sau format" not in c.name]
        kpn_path = raw_cands[0] if raw_cands else (cands[0] if cands else None)
    else:
        kpn_path = kpn_file if kpn_file.exists() else None

    if kpn_path and kpn_path.exists():
        desc = "Đã sẵn sàng"
        if "- sau format" in kpn_path.name:
            desc += " (Bản đã chuẩn hóa 12 cột)"
        else:
            desc += " (File thô AMOS, tự động chuẩn hóa 12 cột)"
        items["kpn"] = {
            "name": "KPN CAB",
            "status": "OK",
            "file": kpn_path.name,
            "path": kpn_path,
            "desc": desc,
            "impact": None
        }
    else:
        items["kpn"] = {
            "name": "KPN CAB",
            "status": "MISSING",
            "file": "Chưa tìm thấy",
            "path": None,
            "desc": "Cần file xuất AMOS chứa hỏng hóc không kế hoạch (*KPN*.xlsx)",
            "impact": "Không tính được hỏng hóc KPN phát sinh trong tháng (Hàng 7)"
        }

    # 2. FINDING NRC
    if not finding_file:
        cands = list(workspace_dir.glob("*FINDING*.xlsx"))
        cands = [c for c in cands if not c.name.startswith("~") and "- phan loai" not in c.name]
        raw_cands = [c for c in cands if "- sau format" not in c.name]
        finding_path = raw_cands[0] if raw_cands else (cands[0] if cands else None)
    else:
        finding_path = finding_file if finding_file.exists() else None

    if finding_path and finding_path.exists():
        desc = "Đã sẵn sàng"
        if "- sau format" in finding_path.name:
            desc += " (Bản đã chuẩn hóa 12 cột)"
        else:
            desc += " (File thô AMOS, tự động chuẩn hóa 12 cột)"
        items["finding"] = {
            "name": "FINDING NRC",
            "status": "OK",
            "file": finding_path.name,
            "path": finding_path,
            "desc": desc,
            "impact": None
        }
    else:
        items["finding"] = {
            "name": "FINDING NRC",
            "status": "MISSING",
            "file": "Chưa tìm thấy",
            "path": None,
            "desc": "Cần file xuất AMOS chứa finding kiểm tra định kỳ (*FINDING*.xlsx)",
            "impact": "Không tính được finding KPN kiểm tra định kỳ (Hàng 7)"
        }

    # 3. ALL ADD
    if not all_add_file:
        cands = list(workspace_dir.glob("*ALL ADD*.xlsx"))
        if not cands:
            cands = list(workspace_dir.glob("*ADD*.xlsx"))
        cands = [c for c in cands if not c.name.startswith("~") and "- phan loai" not in c.name and "- sau format" not in c.name]
        add_path = cands[0] if cands else None
    else:
        add_path = all_add_file if all_add_file.exists() else None

    # Tự động tải từ Google Sheets nếu bị thiếu hoặc người dùng yêu cầu sync
    if (not add_path or not add_path.exists()) or sync_add:
        try:
            target_add = workspace_dir / "ALL ADD.xlsx"
            add_path = fetch_all_add_from_gsheet(target_add)
        except Exception as e:
            print(f"[Cảnh báo] Không thể đồng bộ ALL ADD từ Google Sheets: {e}")

    if add_path and add_path.exists():
        desc = "Đã sẵn sàng (Trích xuất ADD phát sinh Hàng 8 và tồn đọng Hàng 13, 14, 16)"
        if sync_add:
            desc += " [Đã cập nhật từ Google Sheets MAIN1]"
        items["add"] = {
            "name": "ALL ADD",
            "status": "OK",
            "file": add_path.name,
            "path": add_path,
            "desc": desc,
            "impact": None
        }
    else:
        items["add"] = {
            "name": "ALL ADD",
            "status": "MISSING",
            "file": "Chưa tìm thấy",
            "path": None,
            "desc": "Cần file ALL ADD.xlsx hoặc kết nối mạng để tải từ Google Sheets sheet MAIN1",
            "impact": "Không tính được ADD phát sinh (Hàng 8), tồn đọng (Hàng 13), không CLDV (Hàng 14), Item CLDV (Hàng 16)"
        }

    # 4. CHI SO HONG HOC (Kỳ trước/mẫu)
    if not prev_report_file:
        cands = list(workspace_dir.glob("CHI SO HONG HOC*.xlsx"))
        cands = [c for c in cands if not c.name.startswith("~")]
        prev_path = cands[0] if cands else None
    else:
        prev_path = prev_report_file if prev_report_file.exists() else None

    if prev_path and prev_path.exists():
        items["prev"] = {
            "name": "CHI SO HONG HOC",
            "status": "OK",
            "file": prev_path.name,
            "path": prev_path,
            "desc": "Đã sẵn sàng (Kế thừa cuối tháng cũ sang đầu tháng mới Hàng 2-5 và giữ Hàng 9 PTVT)",
            "impact": None
        }
    else:
        items["prev"] = {
            "name": "CHI SO HONG HOC",
            "status": "MISSING",
            "file": "Chưa tìm thấy",
            "path": None,
            "desc": "Cần file báo cáo chỉ số kỳ trước hoặc mẫu (CHI SO HONG HOC - T<x> - CT.xlsx)",
            "impact": "Không kế thừa được số liệu đầu tháng (Hàng 2-5) và số liệu Không đủ PTVT (Hàng 9)"
        }

    all_valid = all(info["status"] == "OK" for info in items.values())
    return {
        "all_valid": all_valid,
        "items": items
    }


def print_preflight_check(check_result: dict) -> bool:
    """In bảng tiền kiểm tra file đầu vào ra console trực quan."""
    print("=" * 75)
    print("      BẢNG TIỀN KIỂM TRA FILE ĐẦU VÀO (PRE-FLIGHT CHECK)")
    print("=" * 75)
    for key, info in check_result["items"].items():
        if info["status"] == "OK":
            icon = "[OK]"
            print(f" {icon}  {info['name']:<18}: {info['file']}")
            print(f"       -> {info['desc']}")
        else:
            icon = "[THIẾU]"
            print(f" {icon} {info['name']:<18}: {info['file']}")
            print(f"       -> Yêu cầu : {info['desc']}")
            print(f"       -> Tác động: {info['impact']}")
    print("-" * 75)
    if check_result["all_valid"]:
        print(" [THÀNH CÔNG] ĐÃ ĐỦ 4/4 FILE ĐẦU VÀO! Sẵn sàng khởi chạy pipeline.")
        print("=" * 75)
        return True
    else:
        missing_count = sum(1 for x in check_result["items"].values() if x["status"] != "OK")
        print(f" [CẢNH BÁO] CHƯA ĐỦ FILE! Đã có {4 - missing_count}/4 file, THIẾU {missing_count} file.")
        print(" Vui lòng bổ sung đầy đủ các file bị thiếu trước khi thực thi để tránh sai sót số liệu.")
        print("=" * 75)
        return False


def run_pipeline(
    workspace_dir: Path,
    report_month: int = None,
    report_year: int = None,
    kpn_file: Path = None,
    finding_file: Path = None,
    all_add_file: Path = None,
    prev_report_file: Path = None,
    output_file: Path = None,
    keep_beginning: bool = False,
    check_only: bool = False,
    sync_add: bool = False
):
    print("=" * 75)
    print("PIPELINE TỰ ĐỘNG TẠO BÁO CÁO CHỈ SỐ HỎNG HÓC HÀNG THÁNG (CiTPD)")
    print("=" * 75)

    # BƯỚC 0: Tiền kiểm tra file đầu vào (Pre-flight Check)
    check_result = check_all_inputs(
        workspace_dir=workspace_dir,
        kpn_file=kpn_file,
        finding_file=finding_file,
        all_add_file=all_add_file,
        prev_report_file=prev_report_file,
        sync_add=sync_add
    )
    is_ready = print_preflight_check(check_result)

    if check_only:
        if not is_ready:
            sys.exit(1)
        return None

    if not is_ready:
        print("\n[LỖI NGỪNG QUY TRÌNH] Không thể chạy tiếp do chưa đủ các file đầu vào bắt buộc!")
        sys.exit(1)

    # Gán các file đã xác thực thành công
    kpn_file = check_result["items"]["kpn"]["path"]
    finding_file = check_result["items"]["finding"]["path"]
    all_add_file = check_result["items"]["add"]["path"]
    prev_report_file = check_result["items"]["prev"]["path"]

    # Xác định tháng / năm báo cáo
    if not report_month:
        m = re.search(r"T(\d{1,2})", prev_report_file.stem, re.IGNORECASE)
        report_month = int(m.group(1)) if m else 10
    if not report_year:
        report_year = 2026

    print(f"-> Thư mục làm việc: {workspace_dir}")
    print(f"-> Tháng báo cáo: Tháng {report_month}/{report_year}")
    print(f"-> File KPN CAB nguồn: {kpn_file.name}")
    print(f"-> File FINDING NRC nguồn: {finding_file.name}")
    print(f"-> File ALL ADD nguồn: {all_add_file.name}")
    print(f"-> File chỉ số kế thừa: {prev_report_file.name}")

    # BƯỚC 1: Format 2 file thô
    formatted_kpn = ensure_formatted(kpn_file)
    formatted_finding = ensure_formatted(finding_file)

    # BƯỚC 2: Phân loại tổ KPN
    rules_cfg_path = find_rules_config_path()
    cfg = load_config(rules_cfg_path)

    kpn_counts1 = classify_kpn_file(formatted_kpn, cfg)
    kpn_counts2 = classify_kpn_file(formatted_finding, cfg)
    total_kpn = kpn_counts1 + kpn_counts2

    # BƯỚC 3: Trích xuất ALL ADD
    add_metrics = extract_all_add_data(all_add_file, report_month, report_year)

    # BƯỚC 4: Kế thừa từ file hiện tại
    base_data = read_base_metrics_from_existing(prev_report_file, keep_beginning=keep_beginning)

    # BƯỚC 5 & 6: Xuất file kết quả
    if not output_file:
        output_file = workspace_dir / f"CHI SO HONG HOC - T{report_month:02d} - CT.xlsx"

    build_monthly_excel(output_file, total_kpn, add_metrics, base_data)

    print("=" * 70)
    print("HOÀN TẤT BÁO CÁO CHỈ SỐ HỎNG HÓC THÀNH CÔNG!")
    print(f"Đường dẫn file: {output_file.resolve()}")
    print("=" * 70)
    return output_file


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Tạo báo cáo chỉ số hỏng hóc hàng tháng.")
    parser.add_argument("--workspace", type=Path, default=Path("."))
    parser.add_argument("--month", type=int, default=10)
    parser.add_argument("--year", type=int, default=2026)
    parser.add_argument("--kpn", type=Path)
    parser.add_argument("--finding", type=Path)
    parser.add_argument("--add", type=Path)
    parser.add_argument("--prev", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--keep-beginning", action="store_true", help="Giữ nguyên hàng 2, 3, 4, 5 của file gốc thay vì lấy hàng 13-16")
    parser.add_argument("--check-only", action="store_true", help="Chỉ kiểm tra tính đầy đủ của 4 file đầu vào mà không chạy pipeline")
    parser.add_argument("--sync-add", action="store_true", help="Tải và đồng bộ dữ liệu mới nhất từ Google Sheets (sheet MAIN1) về ALL ADD.xlsx")
    args = parser.parse_args()

    run_pipeline(
        workspace_dir=args.workspace.resolve(),
        report_month=args.month,
        report_year=args.year,
        kpn_file=args.kpn,
        finding_file=args.finding,
        all_add_file=args.add,
        prev_report_file=args.prev,
        output_file=args.output,
        keep_beginning=args.keep_beginning,
        check_only=args.check_only,
        sync_add=args.sync_add
    )
