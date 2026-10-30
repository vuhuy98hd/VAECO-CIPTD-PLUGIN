---
name: bao-cao-thang-to-chuyen-mon
description: >-
  Tự động hóa lập báo cáo tháng chuyên môn (Tổ Galley - Lavatory) cho Chi nhánh Bảo dưỡng Nội thất (CiTPD).
  Sử dụng kỹ năng này khi người dùng yêu cầu:
  1. Lập hoặc cập nhật báo cáo tháng dạng PowerPoint (.pptx 8 slide) cho Tổ Galley - Lavatory (GALA).
  2. Kế thừa số liệu của dải 4 tuần gần nhất từ file Excel tuần và định luật bảo toàn VAECO.
  3. Cập nhật Bảng Slide 2 & Slide 3, 4 biểu đồ Slide 4, Bảng đánh giá CLDV Slide 5 (sao chép từ báo cáo tuần chốt), Slide 6 (kết quả kế hoạch), Slide 7 (phát sinh) và Slide 8 (kế hoạch tháng tới).
---

# Báo Cáo Tháng Chuyên Môn Tổ Galley - Lavatory (CiTPD)

Kỹ năng này hướng dẫn Agent tự động hóa toàn diện quy trình lập **Báo cáo tháng chuyên môn** (file thuyết trình PowerPoint `.pptx` 8 slide) cho Tổ Quản lý hỏng hóc Galley – Lavatory (GALA) thuộc Chi nhánh Bảo dưỡng Nội thất máy bay (CiTPD - VAECO).

---

## 1. Cấu Trúc Kỹ Năng (Directory Structure)

```text
skills/bao-cao-thang-to-chuyen-mon/
├── SKILL.md                          # Hướng dẫn chính cho Agent
├── Chay_Bao_Cao_Thang.bat            # Script chạy 1-click cho kỹ sư
├── scripts/
│   ├── sync_monthly_data.py          # Module 1: Đồng bộ dải 4 tuần & cập nhật Excel tháng
│   └── generate_monthly_report.py    # Module 2: Sinh file PPTX 8 slide & cập nhật biểu đồ, bảng
├── references/
│   └── quy_tac_bao_toan_thang.md     # Quy chuẩn bảo toàn số liệu & liên kết báo cáo tuần - tháng
└── resources/
    ├── BAO_CAO_THANG_MAU.pptx        # Template PowerPoint 8 slide chuẩn
    └── SO_LIEU_BAO_CAO_THANG_MAU.xlsx# Template Excel số liệu tháng
```

---

## 2. Quy Trình Xử Lý Của Agent (Step-by-Step Workflow)

```mermaid
flowchart TD
    Step1["BƯỚC 1: Xác Định Kỳ Báo Cáo Tháng & Dải 4 Tuần<br>- Tháng M (ví dụ: Tháng 10)<br>- Dải tuần: W_start -> W_end (ví dụ: Tuần 41 -> 44)<br>- Tuần mốc đầu kỳ: W_base = W_start - 1 (Tuần 40)"] --> Step2
    
    Step2["BƯỚC 2: Đồng Bộ Số Liệu & Áp Dụng Định Luật Bảo Toàn<br>- Chạy: python scripts/sync_monthly_data.py --month M --start-week W_s --end-week W_e<br>- Đọc file tuần nguồn (SO LIEU BAO CAO TUAN 2026)<br>- Bảo toàn: ADD tồn cuối = ADD tồn đầu + ADD phát sinh - ADD khắc phục<br>- Ghi vào file SO LIEU BAO CAO THANG.xlsx"] --> Step3
    
    Step3["BƯỚC 3: Tạo File PowerPoint Báo Cáo Tháng<br>- Chạy: python scripts/generate_monthly_report.py --month M --start-week W_s --end-week W_e<br>- Cập nhật S1 (bìa, ngày chốt), S2 & S3 (Bảng 21 chỉ số), S4 (4 biểu đồ)<br>- Đọc file Word tuần chốt (W_end): sao chép S5 (đánh giá CLDV), S6, S7, S8"] --> Step4
    
    Step4["BƯỚC 4: Thẩm Định Kết Quả & Bàn Giao<br>- Kiểm tra file PPTX trong folder THANG M/<br>- Báo cáo kết quả và cung cấp link mở trực tiếp"]
```

---

## 3. Các Đường Dẫn Mạng Nội Bộ Chuẩn

- **Thư mục báo cáo tháng**:
  `\\10.4.4.14\Chi nhanh BD Noi that\CN Noi That\04. Engineering - Planning Div\17. TO GALLEY LAVATORY\02. BAO CAO\02. BAO CAO THANG\2026`
  - File Excel số liệu tháng: `SO LIEU BAO CAO THANG.xlsx`
  - Thư mục tháng đầu ra: `THANG <M>\BAO CAO THANG <M> 2026 - GALA.pptx`
- **Thư mục báo cáo tuần (nguồn kế thừa)**:
  `\\10.4.4.14\Chi nhanh BD Noi that\CN Noi That\04. Engineering - Planning Div\17. TO GALLEY LAVATORY\02. BAO CAO\01. BAO CAO TUAN\2026`
  - File Excel số liệu tuần: `Copy of SO LIEU BAO CAO HANG TUAN-copy.xlsx`
  - File Word báo cáo tuần chốt: `TUAN <W_end>\BAO CAO TUAN <W_end>*.docx`

---

## 4. Chi Tiết Cấu Trúc 8 Slide Trong File PPTX

| Slide | Tên Nội Dung | Nguồn Dữ Liệu & Cách Xử Lý |
| :--- | :--- | :--- |
| **Slide 1** | Bìa Báo Cáo | Cập nhật tên tháng $M/2026$ và ngày chốt cuối tháng (`Nội bài, <last_day>/<M>/2026`). Áp dụng font **Times New Roman**. |
| **Slide 2** | Tổng Hợp Hỏng Hóc (Phần 1) | Điền số liệu tồn đầu tháng (Mục 1), phát sinh trong tháng (Mục 2-4), phân tích PTVT/Downtime (Mục 4.1-4.3), Item CLDV mở (Mục 4.4), ADD khắc phục (Mục 5). Font **Times New Roman**. |
| **Slide 3** | Tổng Hợp Hỏng Hóc (Phần 2) | Điền Item CLDV đóng (Mục 5.1), tồn cuối tháng (Mục 6), KPI mục tiêu (Mục 7 - lấy từ sheet `HONG HOC PHAT SINH THANG`), chênh lệch ADD/CLDV và Đánh giá (Đạt/Chưa đạt). Font **Times New Roman**. |
| **Slide 4** | 4 Biểu Đồ Xu Hướng | Nối thêm điểm tháng $M$ vào 4 biểu đồ Line Markers: (1) Hỏng hóc PS & KPN, (2) ADD tồn & khắc phục, (3) Item CLDV mở/đóng, (4) Item CLDV theo 4 đội tàu. Tự động căn chỉnh lưới 2x2 đối xứng chuẩn slide. |
| **Slide 5** | Đánh Giá Các Item CLDV | Sao chép nguyên vẹn **Bảng 1** (Bảng đánh giá Item CLDV theo 4 đội tàu kèm nguyên nhân/giải pháp) từ file Word báo cáo tuần chốt ($W_{end}$). Chuẩn hóa đánh giá tháng, tự động căn chỉnh khổ bảng, độ rộng 5 cột, cỡ chữ `8.5 pt` để vừa vặn trang slide, không bị tràn đáy. Font **Times New Roman**. |
| **Slide 6** | Kết Quả Thực Hiện Kế Hoạch | Lấy từ **Bảng 2** của file Word tuần chốt ($W_{end}$) để đánh giá tiến độ kế hoạch tháng $M$. Căn chỉnh độ cao dòng và cỡ chữ `8.5 pt` khớp slide. Font **Times New Roman**. |
| **Slide 7** | Phát Sinh Lưu Ý Trong Tháng | Lấy từ **Bảng 3** của file Word tuần chốt ($W_{end}$) (sự vụ nổi bật, oven hỏng, leak...). Tự động chuẩn hóa 6 cột STT và ngày chốt cuối tháng. Font **Times New Roman**. |
| **Slide 8** | Kế Hoạch Thực Hiện Tháng Tới | Lấy từ **Bảng 4** của file Word tuần chốt ($W_{end}$) để lập kế hoạch cho tháng $M+1$. Tiêu đề cột `Kế hoạch thực hiện tháng M+1`. Font **Times New Roman**. |

---

## 5. Quy Chuẩn Tài Nguyên & Mã Nguồn

- Script Module 1: [`scripts/sync_monthly_data.py`](./scripts/sync_monthly_data.py)
- Script Module 2: [`scripts/generate_monthly_report.py`](./scripts/generate_monthly_report.py) (Tích hợp tự động căn chỉnh bảng, chống tràn slide, chuẩn hóa 100% Times New Roman và chống khóa file).
- Script tiện ích font: [`scripts/apply_font_times_new_roman.py`](./scripts/apply_font_times_new_roman.py)
- Tài liệu bảo toàn VAECO: [`references/quy_tac_bao_toan_thang.md`](./references/quy_tac_bao_toan_thang.md)
- Template thuyết trình mẫu: [`resources/BAO_CAO_THANG_MAU.pptx`](./resources/BAO_CAO_THANG_MAU.pptx)
- Template số liệu mẫu: [`resources/SO_LIEU_BAO_CAO_THANG_MAU.xlsx`](./resources/SO_LIEU_BAO_CAO_THANG_MAU.xlsx)

---

## 6. Lệnh Thực Thi Cho Kỹ Sư & Agent

### Cách 1: Chạy 1-Click bằng Batch File
Kỹ sư nhấp đúp file [`Chay_Bao_Cao_Thang.bat`](./Chay_Bao_Cao_Thang.bat) và nhập tháng, dải tuần theo gợi ý.

### Cách 2: Chạy Bằng Dòng Lệnh Python
```bash
# Tạo báo cáo Tháng 10 (dải tuần 41 -> 44)
python scripts/generate_monthly_report.py --month 10 --start-week 41 --end-week 44
```
