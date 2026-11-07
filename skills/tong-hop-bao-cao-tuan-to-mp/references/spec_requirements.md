# Hồ Sơ Đặc Tả Nghiệp Vụ: Tổng Hợp Báo Cáo Tuần Tổ MP (CiTPD)

## 1. Mục Đích
Tự động hóa hoàn toàn quy trình tổng hợp báo cáo tuần của Tổ Quản lý Kỹ thuật Vật tư (Tổ MP) thuộc Chi nhánh Bảo dưỡng Nội thất máy bay (CiTPD) - VAECO.

## 2. Đầu Vào (Inputs)
Thư mục tuần (VD: `TUAN 44`) chứa các báo cáo thành phần:
1. **7 tổ quản lý chuyên môn (.docx):**
   - `*RTVD*.docx` (Tổ Rèm Thảm Vỏ ghế Da)
   - `*IFEC*.docx` (Tổ IFEC)
   - `*YFC*.docx` (Tổ Ghế YFC)
   - `*GALA*.docx` (Tổ Galley - Lavatory)
   - `*LAMINATE*.docx` (Tổ Laminate)
   - `*OTHER*.docx` (Tổ Other)
   - `*GHE C*.docx` / `*C - YD*.docx` (Tổ Ghế C & YD)
2. **Khối Nội trường (.xlsx):**
   - `*FINAL*.xlsx` hoặc `*CIHAB*.xlsx` (Đội CIHAB - Nội Bài)
   - `*CISGB*.xlsx` (Đội CISGB - Tân Sơn Nhất)
3. **Khối Ngoại trường (.docx):**
   - `*CiHAL*.docx` (Ngoại trường HAN)
   - `*CiSGL*.docx` (Ngoại trường SGN)
4. **Xưởng & Kỹ thuật (.docx):**
   - `*CiR&P*.docx` (Phân xưởng Sửa chữa Sản xuất Thiết bị)
   - `*TO EE*.docx` (Tổ Engineering EE)
5. **File theo dõi chỉ số tuần (.xlsx):**
   - `CHỈ SỐ HỎNG HÓC CÁC TUẦN...xlsx`

## 3. Đầu Ra (Outputs)
1. **`BAO CAO TUAN <N>-2026 TO MP.docx`**:
   - 69 bảng biểu chuẩn xác, tích hợp toàn bộ số liệu, kế hoạch và đánh giá từ 11 đơn vị.
2. **`CHỈ SỐ HỎNG HÓC CÁC TUẦN (update <N>).xlsx`**:
   - Cập nhật số liệu của 7 tổ vào sheet `Sheet2`, bảo toàn 100% công thức SUM, trừ và định dạng màu sắc.

## 4. Quy Tắc Số Học & Bảo Toàn
- **Bảng 0 (T00) & Sheet2:**
  - Cột `Số lượng` = Tổng cộng 7 tổ.
  - Hàng 18: `Hỏng hóc ảnh hưởng CLDV cuối tuần (item) + ADD không ảnh hưởng CLDV` = Hàng 17 + Hàng 15.
  - Hàng 19: KPI mục tiêu của từng tổ trong tuần từ sheet `muc tieu`.
  - Hàng 20: Đánh giá (`Đạt` nếu Hàng 18 <= Hàng 19, ngược lại `Không đạt`).
  - Hàng 21: Thay đổi ADD = Hàng 14 - Hàng 1.
  - Hàng 22: Thay đổi item CLDV = Hàng 17 - Hàng 4.
