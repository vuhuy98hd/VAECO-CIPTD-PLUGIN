"""
TOOL FORMAT BÁO CÁO ADD TỪ AMOS (THAY THẾ HOÀN TOÀN FILE VBA .XLAM)
-----------------------------------------------------------------
Chức năng:
1. Đọc trực tiếp file Excel xuất từ AMOS (ví dụ: ADD CLOSE T10.xlsx).
2. Tự động nhận diện dòng tiêu đề (KHÔNG CẦN người dùng phải xóa thủ công hàng đầu tiên).
3. Tra cứu loại tàu bay (AC Type) từ file mạng công ty:
   \\\\10.4.4.16\\CN Noi That\\04. Engineering - Planning Div\\3. Project CiTPD\\01. TOOL MARCO FORMAT ADD\\AC TYPE.xlsx
   (Nếu không có kết nối mạng công ty, tự động dùng danh mục tích hợp sẵn gồm 108 tàu bay).
4. Thực hiện toàn bộ công thức chuẩn hóa dữ liệu:
   - Wo No (Số Work Order)
   - AC (Số đăng bạ tàu bay)
   - AC Type (Loại tàu: A321 CEO, A321 NEO, B787, A350, ATR72...)
   - Open Date (Ngày mở theo định dạng Date của Excel)
   - Class (CAB / IFE)
   - ADD Code (Mã ADD)
   - Info (Giữ nguyên thông tin chi tiết)
   - Work Steps (Các bước thực hiện đã chuẩn hóa)
   - Description (Mô tả trích xuất từ Actions)
   - CODE (Mã MPS)
   - PHUONG AN XEP KHACH (A / B / C)
   - PHAN LOAI HONG HOC (CAT1 / CAT2 / CAT3)
5. Định dạng đầy đủ như macro VBA: độ rộng cột, chiều cao hàng, wrap text, căn giữa, AutoFilter, Zoom 70%.
"""

import sys
import os
import re
from datetime import datetime

# Configure console encoding for Windows
if sys.stdout and hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
if sys.stderr and hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')

import openpyxl
from openpyxl.styles import Font, Alignment
from openpyxl.utils import get_column_letter

# Danh mục ánh xạ số đăng bạ tàu bay sang Loại tàu bay (AC Type)
# Được đồng bộ từ file AC TYPE.xlsx gốc trên mạng công ty (108 tàu bay)
EMBEDDED_AC_MAP = {
    "A323": "A321 CEO", "A324": "A321 CEO", "A325": "A321 CEO", "A326": "A321 CEO",
    "A327": "A321 CEO", "A329": "A321 CEO", "A331": "A321 CEO", "A332": "A321 CEO",
    "A334": "A321 CEO", "A335": "A321 CEO", "A336": "A321 CEO", "A338": "A321 CEO",
    "A339": "A321 CEO", "A353": "A321 CEO", "A354": "A321 CEO", "A356": "A321 CEO",
    "A357": "A321 CEO", "A358": "A321 CEO", "A359": "A321 CEO", "A363": "A321 CEO",
    "A390": "A321 CEO", "A392": "A321 CEO", "A393": "A321 CEO", "A395": "A321 CEO",
    "A396": "A321 CEO", "A397": "A321 CEO", "A398": "A321 CEO", "A399": "A321 CEO",
    "A501": "A321 NEO", "A503": "A321 NEO", "A505": "A321 NEO", "A506": "A321 NEO",
    "A507": "A321 NEO", "A508": "A321 NEO", "A509": "A321 NEO", "A510": "A321 NEO",
    "A511": "A321 NEO", "A512": "A321 NEO", "A513": "A320 NEO", "A514": "A320 NEO",
    "A515": "A320 NEO", "A601": "A321 CEO", "A602": "A321 CEO", "A603": "A321 CEO",
    "A604": "A321 CEO", "A605": "A321 CEO", "A606": "A321 CEO", "A608": "A321 CEO",
    "A609": "A321 CEO", "A610": "A321 CEO", "A611": "A321 CEO", "A612": "A321 CEO",
    "A613": "A321 CEO", "A614": "A321 CEO", "A615": "A321 CEO", "A616": "A321 NEO",
    "A617": "A321 NEO", "A618": "A321 NEO", "A619": "A321 NEO", "A620": "A321 NEO",
    "A621": "A321 NEO", "A622": "A321 NEO", "A623": "A321 NEO", "A624": "A321 NEO",
    "A625": "A321 NEO", "A861": "B787",     "A862": "B787",     "A863": "B787",
    "A864": "B787",     "A865": "B787",     "A866": "B787",     "A867": "B787",
    "A868": "B787",     "A869": "B787",     "A870": "B787",     "A871": "B787",
    "A872": "B787",     "A873": "B787",     "A874": "B787",     "A877": "B787",
    "A878": "B787",     "A879": "B787",     "A886": "A350",     "A887": "A350",
    "A888": "A350",     "A889": "A350",     "A890": "A350",     "A891": "A350",
    "A892": "A350",     "A893": "A350",     "A894": "A350",     "A895": "A350",
    "A896": "A350",     "A897": "A350",     "A898": "A350",     "A899": "A350",
    "B218": "ATR72 - VASCO", "B219": "ATR72 - VASCO", "B220": "ATR72",
    "B221": "ATR72 - VASCO", "B223": "ATR72",         "B225": "ATR72",
    "XU235": "ATR72 - K6",   "XU236": "ATR72 - K6",   "XU350": "A321 - K6",
    "XU353": "A320-K6",      "XU356": "A320-K6",      "XU238": "ATR72 - K6"
}

NETWORK_AC_PATH = r"\\10.4.4.16\CN Noi That\04. Engineering - Planning Div\3. Project CiTPD\01. TOOL MARCO FORMAT ADD\AC TYPE.xlsx"

def load_ac_mapping():
    """Tải bảng ánh xạ AC Type từ ổ mạng nội bộ nếu có kết nối, hoặc dùng bản tích hợp sẵn."""
    mapping = dict(EMBEDDED_AC_MAP)
    if os.path.exists(NETWORK_AC_PATH):
        try:
            wb = openpyxl.load_workbook(NETWORK_AC_PATH, data_only=True)
            ws = wb["Sheet1"]
            for r in range(2, ws.max_row + 1):
                k1 = ws.cell(r, 1).value
                k2 = ws.cell(r, 4).value
                v = ws.cell(r, 2).value or ws.cell(r, 5).value
                if v:
                    v_str = str(v).strip()
                    if k1: mapping[str(k1).strip()] = v_str
                    if k2: mapping[str(k2).strip()] = v_str
            print("[Info] Da cap nhat bang AC TYPE truc tiep tu mang noi bo.")
        except Exception as e:
            print(f"[Warning] Khong the doc file mang ({e}), chuyen sang danh muc co san.")
    else:
        print("[Info] Khong ket noi toi o mang, su dung danh muc AC TYPE tich hop san.")
    return mapping

def excel_trim(s: str) -> str:
    """Tái hiện hàm TRIM của Excel: chỉ xóa khoảng trắng thừa (ASCII 32), không xóa ký tự Tab."""
    s = s.strip(' ')
    return re.sub(r' {2,}', ' ', s)

def parse_row(wo_raw, info_raw, steps_raw, actions_raw, ac_map, legacy_wo=False):
    """Xử lý từng dòng dữ liệu từ file thô AMOS sang 12 cột chuẩn hóa."""
    wo_str = str(wo_raw) if wo_raw is not None else ""
    
    # 1. Wo No
    # Trong VBA cũ: =NUMBERVALUE(LEFT(RC[-1], 7)), điều này khiến các số WO có 8 chữ số bị mất số cuối.
    # Mặc định ở đây lấy ĐẦY ĐỦ số WO thực tế (chuẩn xác nhất).
    if legacy_wo:
        wo_sub = wo_str.replace("(Open)", "")
        try:
            wo_no = int(wo_sub[:7])
        except Exception:
            wo_no = "#VALUE!"
    else:
        first_line = wo_str.split("\n")[0].strip()
        first_digits = re.match(r"^(\d+)", first_line)
        if first_digits:
            wo_no = int(first_digits.group(1))
        else:
            wo_clean = wo_str.replace("(Open)", "").replace("(Closed)", "").strip()
            try:
                wo_no = int(wo_clean)
            except Exception:
                wo_no = wo_clean

    # 2. AC
    info_str = str(info_raw) if info_raw is not None else ""
    ac_idx = info_str.find("AC:")
    if ac_idx != -1:
        nl_idx = info_str.find("\n", ac_idx)
        raw_ac = info_str[ac_idx + 3 : nl_idx] if nl_idx != -1 else info_str[ac_idx + 3:]
    else:
        raw_ac = "#VALUE!"

    # 3. AC Type
    if raw_ac == "#VALUE!":
        ac_type = "#VALUE!"
    else:
        ac_type = ac_map.get(raw_ac.strip(), "#N/A")

    # 4. Open Date
    date_idx = info_str.find("Date:")
    if date_idx != -1:
        nl_idx = info_str.find("\n", date_idx)
        raw_date = info_str[date_idx + 6 : nl_idx].strip() if nl_idx != -1 else info_str[date_idx + 6:].strip()
        try:
            clean_date_str = raw_date.replace(".", "-")
            open_date = datetime.strptime(clean_date_str, "%d-%b-%Y")
        except Exception:
            open_date = "#VALUE!"
    else:
        open_date = "#VALUE!"

    # Chuẩn hóa Work Steps (bỏ 2 dấu xuống dòng đầu do AMOS tự sinh)
    steps_str = str(steps_raw) if steps_raw is not None else ""
    clean_steps = steps_str.lstrip("\n")

    # 10. CODE: trích xuất 14 ký tự sau @MPS
    mps_match = re.search(r"@MPS", clean_steps, re.IGNORECASE)
    if mps_match:
        code_start = mps_match.start() + 5
        code = clean_steps[code_start : code_start + 14]
    else:
        code = "#VALUE!"

    # 5. Class: CAB / IFE
    if code == "#VALUE!":
        class_val = "#VALUE!"
    else:
        r3 = code[-3:] if len(code) >= 3 else ""
        class_val = r3 if r3 in ("CAB", "IFE") else ""

    # 6. ADD Code: 9 ký tự đầu của Work Steps
    add_code = clean_steps[:9] if clean_steps else ""

    # 7. Info
    info_val = info_raw if info_raw is not None else ""

    # 8. Work Steps
    work_steps_val = clean_steps

    # 9. Description: trích xuất từ Actions và xóa ký tự xuống dòng, chấm đầu
    act_str = str(actions_raw) if actions_raw is not None else ""
    s_desc = act_str.replace("\n\n", "").replace("\n", "")
    dot_pos = s_desc.find(".")
    if dot_pos != -1:
        s_desc = s_desc[:dot_pos] + s_desc[dot_pos + 1:]
    description = excel_trim(s_desc)

    # 11. PHUONG AN XEP KHACH
    if code == "#VALUE!":
        pa_xk = "#VALUE!"
    else:
        c5 = code[4:5] if len(code) >= 5 else ""
        pa_xk = c5 if c5 in ("A", "B", "C") else ""

    # 12. PHAN LOAI HONG HOC
    if code == "#VALUE!":
        pl_hh = "#VALUE!"
    else:
        c7_10 = code[6:10] if len(code) >= 10 else ""
        pl_hh = c7_10 if c7_10 in ("CAT1", "CAT2", "CAT3") else ""

    return [
        wo_no,
        raw_ac,
        ac_type,
        open_date,
        class_val,
        add_code,
        info_val,
        work_steps_val,
        description,
        code,
        pa_xk,
        pl_hh
    ]

def format_add_file(input_path: str, output_path: str = None, legacy_wo: bool = False):
    """Hàm xử lý chính: đọc file thô AMOS và xuất file format hoàn chỉnh."""
    if not output_path:
        base, ext = os.path.splitext(input_path)
        output_path = f"{base} - sau format{ext}"

    print("=" * 60)
    print(f"BẮT ĐẦU XỬ LÝ FILE: {input_path}")
    print("=" * 60)

    wb_in = openpyxl.load_workbook(input_path, data_only=True)
    ws_in = wb_in.active

    # Tự động tìm hàng tiêu đề thực sự (chứa 'WO', 'Info', 'Work Steps'...)
    # Người dùng KHÔNG CẦN phải xóa hàng 1 hay bất kỳ hàng nào!
    header_row_idx = None
    for r in range(1, min(ws_in.max_row + 1, 20)):
        val_a = str(ws_in.cell(r, 1).value or "").strip()
        val_b = str(ws_in.cell(r, 2).value or "").strip()
        val_c = str(ws_in.cell(r, 3).value or "").strip()
        if "WO" in val_a and ("Info" in val_b or "Work" in val_c):
            header_row_idx = r
            break

    if header_row_idx is None:
        header_row_idx = 4

    print(f"-> Đã phát hiện dòng tiêu đề tại hàng {header_row_idx}.")
    data_start_row = header_row_idx + 1

    ac_map = load_ac_mapping()

    wb_out = openpyxl.Workbook()
    ws_out = wb_out.active
    ws_out.title = "Sheet1"

    headers = [
        "Wo No", "AC", "AC Type ", "Open Date", "Class", "ADD Code",
        "Info", "Work Steps", "Description", "CODE",
        "PHUONG AN XEP KHACH", "PHAN LOAI HONG HOC"
    ]
    ws_out.append(headers)

    # Khởi tạo định dạng Font và Căn lề
    font_header = Font(name="Calibri", size=11, bold=True)
    font_data = Font(name="Calibri", size=11, bold=False)

    align_header = Alignment(horizontal="center", vertical="center", wrap_text=True)
    align_center = Alignment(horizontal="center", vertical="center", wrap_text=True)
    align_left = Alignment(horizontal=None, vertical="center", wrap_text=True)

    # Định dạng hàng tiêu đề
    ws_out.row_dimensions[1].height = 27.0
    for col_idx in range(1, 13):
        cell = ws_out.cell(1, col_idx)
        cell.font = font_header
        cell.alignment = align_header

    # Các cột căn giữa: Open Date, Class, ADD Code, CODE, Phương án xếp khách, Phân loại hỏng hóc
    center_cols = {4, 5, 6, 10, 11, 12}

    current_out_row = 1
    total_records = 0
    for r in range(data_start_row, ws_in.max_row + 1):
        c1 = ws_in.cell(r, 1).value
        c2 = ws_in.cell(r, 2).value
        c3 = ws_in.cell(r, 3).value
        c4 = ws_in.cell(r, 4).value

        # Bỏ qua các dòng trống cuối file
        if not c1 and not c2 and not c3 and not c4:
            continue

        row_vals = parse_row(c1, c2, c3, c4, ac_map, legacy_wo=legacy_wo)
        ws_out.append(row_vals)
        current_out_row += 1
        total_records += 1

        ws_out.row_dimensions[current_out_row].height = 102.0
        for col_idx in range(1, 13):
            cell = ws_out.cell(current_out_row, col_idx)
            cell.font = font_data
            cell.alignment = align_center if col_idx in center_cols else align_left
            if col_idx == 4 and isinstance(cell.value, datetime):
                cell.number_format = "mm-dd-yy"

    # Thiết lập độ rộng cột chuẩn
    col_widths = {
        "A": 11.43,
        "B": 13.0,
        "C": 13.0,
        "D": 17.71,
        "E": 11.43,
        "F": 13.0,
        "G": 20.71,
        "H": 38.71,
        "I": 35.0,
        "J": 20.29,
        "K": 29.57,
        "L": 29.29
    }
    for col_letter, width in col_widths.items():
        ws_out.column_dimensions[col_letter].width = width

    # Zoom hiển thị 70%
    ws_out.sheet_view.zoomScale = 70

    # Bật bộ lọc AutoFilter cho toàn bộ bảng
    if current_out_row >= 1:
        ws_out.auto_filter.ref = f"A1:L{current_out_row}"

    wb_out.save(output_path)
    print("=" * 60)
    print(f"XỬ LÝ HOÀN TẤT!")
    print(f"-> Tổng số dòng dữ liệu: {total_records}")
    print(f"-> File kết quả đã lưu: {output_path}")
    print("=" * 60)
    return output_path

def main():
    # Kiểm tra tham số dòng lệnh
    args = sys.argv[1:]
    legacy_mode = False
    input_files = []

    for arg in args:
        if arg == "--legacy-wo":
            legacy_mode = True
        elif not arg.startswith("--"):
            input_files.append(arg)

    if input_files:
        for file_path in input_files:
            if os.path.exists(file_path):
                format_add_file(file_path, legacy_wo=legacy_mode)
            else:
                print(f"[Error] Khong tim thay file: {file_path}")
    else:
        # Nếu chạy không kèm tham số:
        # 1. Tìm các file dạng ADD CLOSE *.xlsx trong thư mục hiện tại
        current_dir = os.path.dirname(os.path.abspath(__file__))
        candidates = [
            f for f in os.listdir(current_dir)
            if f.lower().endswith(".xlsx")
            and not f.lower().endswith("- sau format.xlsx")
            and not f.startswith("~")
            and not f.startswith("test_")
        ]
        
        # Lọc ưu tiên file có tên ADD CLOSE
        add_close_candidates = [f for f in candidates if "add close" in f.lower()]
        target_candidates = add_close_candidates if add_close_candidates else candidates

        if target_candidates:
            print(f"Tìm thấy file trong thư mục: {target_candidates[0]}")
            target_path = os.path.join(current_dir, target_candidates[0])
            format_add_file(target_path, legacy_wo=legacy_mode)
        else:
            # Mở hộp thoại chọn file Tkinter
            try:
                import tkinter as tk
                from tkinter import filedialog
                root = tk.Tk()
                root.withdraw()
                file_selected = filedialog.askopenfilename(
                    title="Chọn file báo cáo ADD Excel từ AMOS",
                    filetypes=[("Excel Files", "*.xlsx"), ("All Files", "*.*")]
                )
                if file_selected:
                    format_add_file(file_selected, legacy_wo=legacy_mode)
                else:
                    print("Người dùng đã hủy chọn file.")
            except Exception as e:
                print(f"Không thể mở hộp thoại chọn file: {e}")

if __name__ == "__main__":
    main()
