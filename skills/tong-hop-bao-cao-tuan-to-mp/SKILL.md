---
name: tong-hop-bao-cao-tuan-to-mp
description: >-
  Tự động hóa tổng hợp báo cáo tuần toàn diện từ 11 đơn vị và tổ chuyên môn
  (RTVD, IFEC, YFC, GALA, LAMINATE, OTHER, GHE C/YD, CIHAB, CISGB, CIHAL, CISGL, CiR&P, TO EE)
  về Tổ MP (Material Planning). Tự động cập nhật 69 bảng biểu trong Báo cáo Master Word (.docx)
  và bảo toàn 100% công thức Excel Sheet2 trong file CHỈ SỐ HỎNG HÓC CÁC TUẦN.
---

# Kỹ Năng: Tổng Hợp Báo Cáo Tuần Toàn Diện Về Tổ MP (CiTPD)

Kỹ năng này thuộc `vaeco-citpd-plugin`, đóng vai trò là **Master Aggregator** cấp Chi nhánh Bảo dưỡng Nội thất máy bay (CiTPD). Kỹ năng tự động quét, bóc tách và tích hợp dữ liệu từ 11 báo cáo đơn vị/tổ thành:
1. **File Word Master:** `BAO CAO TUAN <N>-2026 TO MP.docx` (69 bảng biểu hoàn chỉnh).
2. **File Excel Chỉ Số Tuần:** `CHỈ SỐ HỎNG HÓC CÁC TUẦN (update <N>).xlsx` (Sheet `Sheet2` bảo toàn 100% công thức SUM).

---

## 1. Dòng Chảy Dữ Liệu (Data Pipeline)

```mermaid
flowchart LR
    subgraph Inputs["11 Báo Cáo Thành Phần"]
        T["7 Tổ Chuyên Môn (.docx)"]
        B["Nội Trường: CIHAB & CISGB (.xlsx)"]
        L["Ngoại Trường: CIHAL & CISGL (.docx)"]
        S["Xưởng CiR&P & Tổ EE (.docx)"]
    end

    subgraph Script["Pipeline Engine (aggregate_weekly_mp.py)"]
        Scan["Quét tự động theo từ khóa"]
        T00["Trích xuất Table 0 & Tính Bảng 0 Master"]
        Merge["Ghép 68 bảng biểu vào Master Template"]
        Xls["Cập nhật Sheet2 bảo toàn 100% SUM"]
    end

    subgraph Outputs["Sản Phẩm Đầu Ra"]
        DocOut["BAO CAO TUAN <N>-2026 TO MP.docx"]
        XlsOut["CHỈ SỐ HỎNG HÓC CÁC TUẦN (update).xlsx"]
    end

    Inputs --> Scan --> T00 & Merge & Xls --> Outputs
```

---

## 2. Hướng Dẫn Sử Dụng CLI

### Cú pháp cơ bản:
```bash
python scripts/aggregate_weekly_mp.py \
  --week-folder "F:/ANTIGRAVITY PROJECT/50. AGENT TONG HOP BAO CAO TUAN CAC TO/TUAN 44" \
  --template-doc "resources/TEMPLATE_BAO_CAO_TUAN_MP.docx" \
  --template-xlsx "resources/TEMPLATE_CHI_SO_TUAN.xlsx" \
  --output-doc "Ket_Qua/BAO CAO TUAN 44-2026 TO MP.docx" \
  --output-xlsx "Ket_Qua/CHỈ SỐ HỎNG HÓC CÁC TUẦN (update 44).xlsx" \
  --week-num 44
```

### Các cờ tham số bắt buộc:
| Tham số | Bắt buộc | Ý nghĩa |
| :--- | :---: | :--- |
| `--week-folder` | Có | Thư mục chứa các file báo cáo thành phần của tuần. |
| `--template-doc` | Có | Đường dẫn file Word Master template gốc (`resources/TEMPLATE_BAO_CAO_TUAN_MP.docx`). |
| `--template-xlsx` | Có | Đường dẫn file Excel template gốc (`resources/TEMPLATE_CHI_SO_TUAN.xlsx`). |
| `--output-doc` | Có | Đường dẫn xuất file Word Master hoàn chỉnh. |
| `--output-xlsx` | Có | Đường dẫn xuất file Excel đã cập nhật Sheet2. |
| `--week-num` | Không | Số tuần báo cáo (mặc định tự động nhận diện từ tên thư mục). |

---

## 3. Bản Đồ 69 Bảng Biểu (Table Mapping)

- **Bảng 0 (T00):** Tổng hợp 21 chỉ số của 7 tổ chuyên môn (RTVD, IFEC, YFC, GALA, LAMINATE, OTHER, GHE C/YD). Cột `Số lượng` tự động tính tổng 7 tổ.
- **Bảng 1 (T01):** ADD ảnh hưởng khai thác liên quan hệ thống tàu bay.
- **Bảng 2 – 37 (T02 – T37):** Lần lượt là 5 bảng chuyên môn của 7 tổ (Đánh giá, Kế hoạch thực hiện, Phát sinh, Kế hoạch tuần tới, Chi tiết ADD tuần tới).
- **Bảng 38 – 43 (T38 – T43):** Báo cáo Nội trường CIHAB (trích xuất từ `FINAL.xlsx`).
- **Bảng 44 – 48 (T44 – T48):** Báo cáo Nội trường CISGB (trích xuất từ `CISGB.xlsx`).
- **Bảng 49 – 54 (T49 – T54):** Báo cáo Ngoại trường CIHAL (`CiHAL.docx`).
- **Bảng 55 – 60 (T55 – T60):** Báo cáo Ngoại trường CISGL (`CiSGL.docx`).
- **Bảng 61 – 64 (T61 – T64):** Báo cáo Phân xưởng sửa chữa (`CiR&P.docx`).
- **Bảng 65 – 68 (T65 – T68):** Báo cáo Tổ Kỹ thuật (`TO EE.docx`).

---

## 4. Common Mistakes & Khắc Phục (Xử Lý Sự Cố)

### Lỗi 1: File Excel hoặc Word đang mở trên mạng nội bộ gây Permission Denied
- **Hiện tượng:** Script báo `PermissionError: [Errno 13] Permission denied`.
- **Nguyên nhân:** File đang được người khác mở trên ổ mạng LAN hoặc Excel đang giữ lock.
- **Khắc phục:** Đóng file trước khi chạy, hoặc xuất ra thư mục cục bộ rồi copy lại vào ổ mạng.

### Lỗi 2: Tên file tuần mới không chứa từ khóa nhận diện tổ
- **Hiện tượng:** Log báo `[WARN] Có đơn vị/tổ chưa có file trong thư mục: YFC, LAMINATE...`.
- **Nguyên nhân:** Kỹ sư đổi tên file khác quy ước chuẩn (VD: lưu thành `Bao_cao_tuan.docx` thay vì `BAO CAO TUAN 45 TO YFC.docx`).
- **Khắc phục:** Đổi tên file bổ sung từ khóa nhận diện: `RTVD`, `IFEC`, `YFC`, `GALA`, `LAMINATE`, `OTHER`, `GHE C`, `CiHAL`, `CiSGL`, `CiR&P`, `TO EE`, `FINAL`, `CISGB`.

### Lỗi 3: Mất công thức tính tổng trong file Excel Sheet2
- **Hiện tượng:** Cột `Số lượng` (Cột C) hoặc các dòng 18, 21, 22 không tự nhảy số khi mở Excel.
- **Nguyên nhân:** Dùng script ghi đè toàn bộ sheet hoặc tự vẽ lại bảng từ đầu.
- **Khắc phục:** Script luôn sử dụng chế độ khóa chặt Golden Template: chỉ ghi giá trị thô vào các ô D2:J18 và D20:J20, bảo toàn nguyên vẹn 100% công thức `=SUM(D...:J...)`, `=D18+D16`, `=D15-D2`.
