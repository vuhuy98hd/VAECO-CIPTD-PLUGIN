# Quy Chuẩn & Định Luật Bảo Toàn Số Liệu Báo Cáo Tuần (CiTPD)

Tài liệu này quy định chi tiết toàn bộ các quy tắc toán học, bảo toàn dữ liệu và logic phân loại áp dụng cho Báo cáo tuần chuyên môn Tổ Galley - Lavatory.

---

## 1. Quy Tắc Thiết Bị CLDV
- **Quy tắc cốt lõi:** `Thiết bị ảnh hưởng CLDV = ADD ảnh hưởng CLDV`
- Áp dụng trên sheet `SO LIEU BAO CAO TUAN 2026`:
  - `Cột E` (Thiết bị ảnh hưởng CLDV) = `Cột D` (ADD ảnh hưởng CLDV).
  - `Cột F` (`Item hỏng hóc CLDV + ADD không ảnh hưởng`) = `Cột C + Cột E = Cột B (ADD tồn)`.
- Áp dụng trên Bảng 0 báo cáo Word:
  - Mục `6.2 ADD ảnh hưởng CLDV` = Mục `6.2.1 Hỏng hóc ảnh hưởng CLDV cuối tuần (item)`.

---

## 2. Hệ Thống Định Luật Bảo Toàn Số Liệu
Tại bất kỳ tuần $W$ nào, các chỉ số phải tuân thủ nghiêm ngặt phương trình cân bằng:

1. **Bảo toàn ADD tổng thể:**
   $$\text{ADD tồn}(W) = \text{ADD tồn}(W-1) + \text{ADD phát sinh}(W) - \text{ADD khắc phục}(W)$$
   $$\Rightarrow \text{ADD khắc phục}(W) = \text{ADD tồn}(W-1) + \text{ADD phát sinh}(W) - \text{ADD tồn}(W)$$

2. **Bảo toàn Item CLDV:**
   $$\text{Item CLDV tồn}(W) = \text{Item CLDV tồn}(W-1) + \text{Item mở}(W) - \text{Item đóng}(W)$$
   $$\Rightarrow \text{Item đóng}(W) = \text{Item tồn}(W-1) + \text{Item mở}(W) - \text{Item tồn}(W)$$

3. **Cân đối Hỏng hóc:**
   $$\text{Hỏng hóc phát sinh} = \text{ADD phát sinh} + \text{KPN}$$
   $$\text{Hỏng hóc khắc phục} = \text{ADD khắc phục} + \text{KPN}$$

4. **Phân bổ 4 đội tàu:**
   $$\text{A321} + \text{A350} + \text{B787} + \text{A320} = \text{Item CLDV tồn}(W)$$

---

## 3. Quy Chuẩn Biểu Đồ 6 Tuần & Bộ Đệm OpenXML
- Dải dữ liệu hiển thị trên cả 4 biểu đồ luôn cắt đúng **6 tuần gần nhất**: từ tuần $W - 5$ đến tuần $W$.
- Giúp biểu đồ thoáng mắt, tập trung vào biến động ngắn hạn, không bị tràn dải ô hay đè chữ.
- **Bảo toàn dữ liệu cache đồ thị OpenXML**:
  - Đồng bộ trục hoành (`<c:cat>`) cho 100% các series trong cùng biểu đồ, tuyệt đối không để lệch tuần giữa các series.
  - Xử lý giá trị công thức Excel: Cột 11 (`Hỏng hóc phát sinh`) và Cột 12 (`Hỏng hóc khắc phục`) là công thức `=I+J` và `=H+J`. Khi đọc bằng OpenXML / openpyxl `data_only=True`, nếu ô chưa được Excel tính toán trả về `None` hoặc công thức thô, script phải tự động tính toán từ các số liệu gốc (`ADD phát sinh + KPN` và `ADD khắc phục + KPN`) để nạp vào `<c:numCache>`, ngăn chặn lỗi biểu đồ phát sinh và KPN bị rỗng/trắng.
