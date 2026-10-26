#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
TOOL PIPELINE TỰ ĐỘNG HÓA BÁO CÁO HỎNG HÓC C & YD THEO THÁNG
-----------------------------------------------------------
Quy trình:
  1. Quét toàn bộ file Excel thô từ AMOS trong thư mục tháng.
  2. Tự động chạy format chuẩn hóa 12 cột (thay thế VBA macro).
  3. Tự động chạy phân khoang (thêm cột 13 PHÂN KHOANG: KHOANG C, YD, Y, COCKPIT).
  4. Lưu kết quả sạch sẽ vào thư mục 'KET_QUA_PHAN_KHOANG' với tên gốc.
  5. Xuất bảng thống kê tổng hợp số liệu phân bổ khoang cho từng file.
"""

import os
import sys
import argparse
from pathlib import Path
from collections import Counter

# Configure console encoding for Windows
if sys.stdout and hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
if sys.stderr and hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')

import openpyxl

# Import format and phan khoang modules
CURRENT_DIR = Path(__file__).resolve().parent
PROJECT_DIR = CURRENT_DIR.parent
REF_DIR = PROJECT_DIR / "references"
DEFAULT_CATALOG = REF_DIR / "code-catalog.md"

sys.path.insert(0, str(CURRENT_DIR))
try:
    from format_add_report import format_add_file
    from add_phan_khoang import process_file, load_catalog
except ImportError as e:
    print(f"[Error] Không thể import module nội bộ: {e}")
    sys.exit(1)


def is_already_formatted(file_path: Path) -> bool:
    """Kiểm tra xem file đã được format 12 cột hay vẫn là file AMOS thô."""
    try:
        wb = openpyxl.load_workbook(file_path, read_only=True)
        ws = wb.active
        first_row = [str(ws.cell(1, c).value or "").strip() for c in range(1, min(ws.max_column + 1, 15))]
        wb.close()
        # Nếu dòng 1 có 'Wo No' hoặc 'AC Type' thì đã format
        header_text = " ".join(first_row).upper()
        if "WO NO" in header_text and "AC TYPE" in header_text:
            return True
        return False
    except Exception:
        return False


def run_pipeline(
    input_target: str,
    output_dir: str = None,
    legacy_wo: bool = False,
    catalog_path: str = None
):
    target = Path(input_target).resolve()
    if not target.exists():
        print(f"[Lỗi] Đường dẫn không tồn tại: {target}")
        return

    # Xác định danh sách file cần xử lý
    files_to_process = []
    if target.is_dir():
        base_dir = target
        for f in sorted(target.glob("*.xlsx")):
            # Bỏ qua file tạm Excel (~$), file kết quả cũ, hoặc file nằm trong thư mục output
            if f.name.startswith("~$"):
                continue
            if "KET_QUA" in f.name.upper() or "TONG HOP" in f.name.upper():
                continue
            if "ITEM CLDV" in f.name.upper() or "ITEM_CLDV" in f.name.upper():
                continue
            files_to_process.append(f)
    else:
        base_dir = target.parent
        files_to_process = [target]

    if not files_to_process:
        print(f"[Thông báo] Không tìm thấy file Excel (.xlsx) hợp lệ nào tại: {target}")
        return

    # Thư mục xuất kết quả mặc định
    if output_dir:
        out_dir_path = Path(output_dir).resolve()
    else:
        out_dir_path = base_dir / "KET_QUA_PHAN_KHOANG"
    out_dir_path.mkdir(parents=True, exist_ok=True)

    # Tải danh mục code catalog
    cat_file = Path(catalog_path) if catalog_path else DEFAULT_CATALOG
    if not cat_file.exists():
        print(f"[Cảnh báo] Không tìm thấy catalog tại {cat_file}, sẽ dùng quy tắc detect_zone.")
    catalog = load_catalog(cat_file)
    print(f"-> Đã nạp danh mục mã CODE: {len(catalog)} mục.")
    print(f"-> Thư mục kết quả: {out_dir_path}")
    print(f"-> Tổng số file cần xử lý: {len(files_to_process)}")
    print("=" * 80)

    summary_results = []

    for idx, fpath in enumerate(files_to_process, start=1):
        clean_name = fpath.name
        print(f"\n[{idx}/{len(files_to_process)}] Đang xử lý: {clean_name} ...")
        
        target_out_file = out_dir_path / clean_name

        # Bước 1: Format file (nếu là file thô)
        already_fmt = is_already_formatted(fpath)
        if already_fmt:
            print("  -> File đã có cấu trúc 12 cột, chuyển thẳng sang phân khoang.")
            # Copy hoặc dùng file để phân khoang
            import shutil
            shutil.copy2(fpath, target_out_file)
        else:
            print("  -> Phát hiện file thô AMOS, tiến hành format chuẩn hóa 12 cột...")
            format_add_file(str(fpath), output_path=str(target_out_file), legacy_wo=legacy_wo)

        # Bước 2: Phân khoang (thêm/cập nhật cột 13 PHÂN KHOANG)
        print("  -> Đang thực hiện phân loại Khoang C, YD, Y, Cockpit...")
        saved_file, counts, source_counts, blanks = process_file(
            target_out_file,
            catalog,
            output_dir=None, # Đã nằm trong target_out_file
            target_col=13
        )

        total_rows = sum(counts.values())
        c_count = counts.get("KHOANG C", 0)
        yd_count = counts.get("KHOANG YD", 0)
        y_count = counts.get("KHOANG Y", 0)
        cockpit_count = counts.get("COCKPIT", 0)
        blank_count = len(blanks)

        summary_results.append({
            "file": clean_name,
            "total": total_rows,
            "c": c_count,
            "yd": yd_count,
            "y": y_count,
            "cockpit": cockpit_count,
            "blank": blank_count,
            "saved_as": saved_file
        })

        print(f"  [OK] Đã hoàn thành! Tổng: {total_rows} dòng | C: {c_count} | YD: {yd_count} | Y: {y_count} | Cockpit: {cockpit_count} | Trống: {blank_count}")

    # In bảng tổng hợp kết quả
    print("\n" + "=" * 90)
    print("                      BÁO CÁO TỔNG HỢP KẾT QUẢ PHÂN KHOANG")
    print("=" * 90)
    header_fmt = "{:<28} | {:>7} | {:>9} | {:>10} | {:>9} | {:>8} | {:>6}"
    row_fmt    = "{:<28} | {:>7} | {:>9} | {:>10} | {:>9} | {:>8} | {:>6}"
    print(header_fmt.format("Tên file", "Tổng số", "Khoang C", "Khoang YD", "Khoang Y", "Cockpit", "Trống"))
    print("-" * 90)

    tot_all = tot_c = tot_yd = tot_y = tot_cockpit = tot_blank = 0
    for r in summary_results:
        display_name = r["file"] if len(r["file"]) <= 28 else r["file"][:25] + "..."
        print(row_fmt.format(display_name, r["total"], r["c"], r["yd"], r["y"], r["cockpit"], r["blank"]))
        tot_all += r["total"]
        tot_c += r["c"]
        tot_yd += r["yd"]
        tot_y += r["y"]
        tot_cockpit += r["cockpit"]
        tot_blank += r["blank"]

    print("-" * 90)
    print(row_fmt.format("TỔNG CỘNG", tot_all, tot_c, tot_yd, tot_y, tot_cockpit, tot_blank))
    print("=" * 90)
    print(f"\n[HOÀN TẤT] Toàn bộ file kết quả đã được lưu tại:")
    print(f"-> {out_dir_path}\n")


def main():
    parser = argparse.ArgumentParser(description="Chạy quy trình format và phân khoang tự động cho dữ liệu hỏng hóc tháng.")
    parser.add_argument("input", nargs="?", help="Đường dẫn file hoặc thư mục tháng chứa các file Excel thô.")
    parser.add_argument("--output-dir", help="Thư mục lưu kết quả (mặc định: subfolder KET_QUA_PHAN_KHOANG).")
    parser.add_argument("--catalog", help="Đường dẫn file code-catalog.md tùy chỉnh.")
    parser.add_argument("--legacy-wo", action="store_true", help="Dùng số WO 7 chữ số kiểu cũ.")

    args = parser.parse_args()

    target_path = args.input
    if not target_path:
        # Nếu không truyền đường dẫn, mở hộp thoại chọn thư mục
        try:
            import tkinter as tk
            from tkinter import filedialog
            root = tk.Tk()
            root.withdraw()
            root.attributes('-topmost', True)
            print("Vui lòng chọn thư mục chứa các file Excel thô của tháng trong cửa sổ vừa hiện...")
            chosen = filedialog.askdirectory(title="Chọn thư mục chứa các file Excel thô của tháng")
            if chosen:
                target_path = chosen
            else:
                print("Người dùng đã hủy chọn thư mục.")
                return
        except Exception as e:
            print(f"Không thể mở cửa sổ chọn thư mục ({e}). Vui lòng nhập đường dẫn thư mục qua dòng lệnh.")
            return

    run_pipeline(
        target_path,
        output_dir=args.output_dir,
        legacy_wo=args.legacy_wo,
        catalog_path=args.catalog
    )


if __name__ == "__main__":
    main()
