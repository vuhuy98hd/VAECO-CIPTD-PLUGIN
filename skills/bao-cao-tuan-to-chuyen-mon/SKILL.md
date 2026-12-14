---
name: bao-cao-tuan-to-chuyen-mon
description: >-
  Tự động hóa lập báo cáo tuần chuyên môn (Tổ Galley - Lavatory) cho Chi nhánh Bảo dưỡng Nội thất (CiTPD) — Version 2 (Format mới GĐ sửa T12).
  Sử dụng kỹ năng này khi người dùng yêu cầu:
  1. Lập hoặc cập nhật báo cáo tuần cho Tổ Galley - Lavatory (GALA) theo form mới T12.
  2. Đồng bộ số liệu tuần từ Google Sheets (sheet MAIN1) vào file SO LIEU BAO CAO.xlsx (sheet 'BC Tuan REv T12' và 'Sheet1').
  3. Cập nhật Bảng 0 (38 dòng, 6 nhóm I–VI), Bảng 1 (phân rã động theo đội tàu), Bảng 5 (kế hoạch tuần tới) và 4 biểu đồ 6–8 tuần gần nhất liên kết 'BC Tuan REv T12' vào file Word (.docx).
---

# Báo Cáo Tuần Chuyên Môn Tổ Galley - Lavatory (CiTPD) — Version 2 (T12)

Kỹ năng tự động hóa toàn diện quy trình lập **Báo cáo tuần chuyên môn** cho Tổ Quản lý hỏng hóc Galley – Lavatory (GALA) theo **Version 2 (Format mới GĐ sửa T12)**.

- **Nguồn dữ liệu Excel chuẩn:** `SO LIEU BAO CAO.xlsx` (`\\10.4.4.14\Chi nhanh BD Noi that\CN Noi That\04. Engineering - Planning Div\17. TO GALLEY LAVATORY\02. BAO CAO\01. BAO CAO TUAN\2026\SO LIEU BAO CAO.xlsx`)
- **Form Word mẫu chuẩn:** `resources/BAO_CAO_TUAN_MAU_T12.docx` (theo bản `BAO CAO TUAN 50-2026 TO GALA (final).docx`)

---

## 1. Cấu Trúc Kỹ Năng

```text
skills/bao-cao-tuan-to-chuyen-mon/
├── SKILL.md                             # Tài liệu chỉ dẫn chính (Version 2 - T12)
├── Chay_Bao_Cao_Tuan.bat                # Launcher chạy Pha 1 (Sync + Generate)
├── Cap_Nhat_Ke_Hoach_Tuan.bat           # Launcher chạy Pha 2 (Tính lại Bảng 0 + Bảng 5)
├── scripts/
│   ├── sync_weekly_data.py              # Module 1: Đồng bộ MAIN1 -> BC Tuan REv T12 & Sheet1
│   ├── generate_weekly_report.py        # Module 2: Sinh Word T12 (Bảng 0 38 dòng + Bảng 1 + 4 biểu đồ)
│   └── update_plan_table.py             # Module 3: Pha 2 (tính trực tiếp 1.6, 4.6, 5.2 + cập nhật Bảng 5)
├── references/
│   └── quy_tac_bao_toan.md              # Định luật bảo toàn số liệu & quy tắc CLDV
└── resources/
    ├── BAO_CAO_TUAN_MAU_T12.docx        # Mẫu Word Version 2 (T12)
    ├── BAO_CAO_TUAN_MAU.docx            # Mẫu Word Version 1 (lưu tham chiếu)
    └── SO_LIEU_BAO_CAO_HANG_TUAN_MAU.xlsx
```

---

## 2. Quy Trình 2 Pha (Version 2 - T12)

### Pha 1: Khởi tạo báo cáo tuần
1. **Đồng bộ `MAIN1` → `SO LIEU BAO CAO.xlsx`:**
   ```bash
   python scripts/sync_weekly_data.py --week <W> --excel "<đường dẫn SO LIEU BAO CAO.xlsx>"
   ```
   - Lọc dữ liệu Tổ GALA, làm mới danh sách ADD CLDV open vào `Sheet1`.
   - Tính mục **3.4** (*ADD ảnh hưởng CLDV phát sinh*): lọc từ `MAIN1` có `MUC DO ANH HUONG = Ảnh hưởng CLDV` và `OPEN DATE` (cột C) trong kỳ báo cáo.
   - Lưu metadata phụ `.t12_meta_w<W>.json`.
   - *(Tùy chọn `--no-update-rev` để giữ nguyên số liệu hiện có trong `BC Tuan REv T12`, chỉ làm mới `Sheet1` và tính `3.4`.)*

2. **Sinh báo cáo Word (.docx) & 4 biểu đồ:**
   ```bash
   python scripts/generate_weekly_report.py --week <W> --excel "<SO LIEU BAO CAO.xlsx>" --template "<file tuần trước>" --chart-weeks 7 --interactive
   ```
   - **Bảng 0 (38 dòng, 6 nhóm I–VI):**
     - `1.2`, `3.1b` (hỏng hóc CLDV), `3.2b` (khắc phục ngay CLDV), `4.2`: kỹ sư tự điền (hoặc nhập nhanh qua `--interactive` / `--item-1-2`, `--item-4-2`).
     - `1.5 = 1.1 - 1.3`, `4.5 = 4.1 - 4.3`.
     - **`1.6 = 1.2 - 1.4`**, **`4.6 = 4.2 - 4.4`**, **`5.2 = 4.2 - 2.2`** (tự tính thẳng thành số ngay khi có `1.2` / `4.2`).
     - **`2.2`**: tự động lấy từ mục **`6.2`** của báo cáo kỳ trước (`--template`).
     - **`3.4`**: lấy từ `MAIN1` (qua `.t12_meta_w<W>.json` hoặc tải trực tiếp).
     - Nhóm V (`5.1..5.4`): tự tính `IV - II` có dấu `+/-`.
   - **4 Biểu đồ (liên kết `BC Tuan REv T12`, 6–8 tuần gần nhất, mặc định 7 tuần `W-6 → W`):**
     - `chart1.xml`: `Hỏng hóc PHÁT SINH` (Block 1: R2, R3, R4).
     - `chart2.xml`: `ADD` (Block 2: R2, R3, R4).
     - `chart3.xml`: `item HỎNG HÓC cldv theo đội tàu` (Block 3: R31–R34).
     - `chart4.xml`: `ITEM HỎNG HÓC CLDV` (Block 4: R31–R33).
     - Tự động cập nhật cả `<c:f>` lẫn bộ đệm `<c:strCache>` / `<c:numCache>` và tự tính công thức `+/-` khi `openpyxl` mất cache.
   - **Bảng 1 (động theo đội tàu):** Tự động tính lại chênh lệch `ADD tồn` & `Item CLDV` so với tuần `W-1`, gom nhóm chi tiết từ `Sheet1`.

### Pha 2: Tính lại Bảng 0 & chốt Kế hoạch tuần tới (Bảng 5)
Sau khi kỹ sư điền `1.2`, `4.2`, `3.1b`, `3.2b` và chỉnh sửa cột **Giải Pháp** trong Bảng 1 (cú pháp `<Tàu> <Mã ADD> <KP/Khắc phục/T/S> [tại] <HAN/SGN> <Ngày>`) rồi lưu Word:
```bash
python scripts/update_plan_table.py --week <W> --docx "<file Word>" --excel "<SO LIEU BAO CAO.xlsx>"
```
- Tự động đọc `1.2`, `4.2`, `2.2`, `1.4`, `4.4` từ Bảng 0 và **ghi thẳng kết quả số** vào **`1.6`**, **`4.6`**, **`5.2`**.
- Đối chiếu câu hành động trong Bảng 1 với `Sheet1` (fallback `MAIN1`) và cập nhật **Bảng 5**.
