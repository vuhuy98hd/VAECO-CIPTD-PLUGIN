# Quy Tắc Bảo Toàn Số Liệu & Nghiệp Vụ Báo Cáo Tháng Tổ Galley - Lavatory (CiTPD)

Tài liệu này quy chuẩn hóa toàn bộ công thức toán học, nguyên tắc bảo toàn dữ liệu và mối liên kết giữa Báo cáo tuần và Báo cáo tháng của Tổ Quản lý hỏng hóc Galley – Lavatory (GALA).

---

## 1. Nguyên Tắc Kế Thừa Dữ Liệu 4 Tuần Gần Nhất

Một kỳ báo cáo tháng $M$ được xác định dựa trên dải 4 tuần liên tiếp $W_{start} \rightarrow W_{end}$ (ví dụ: Tháng 10 tương ứng từ Tuần 41 đến Tuần 44):
- **Tuần mốc đầu kỳ ($W_{base} = W_{start} - 1$)**: Là tuần ngay trước dải (ví dụ với Tháng 10 thì $W_{base}$ là Tuần 40).
- **Tuần mốc cuối kỳ ($W_{end}$)**: Là tuần chốt tháng (ví dụ với Tháng 10 thì $W_{end}$ là Tuần 44).

---

## 2. Hệ Thống Công Thức Bảo Toàn Số Liệu (Slide 2 & Slide 3)

### 2.1. Số liệu tồn đầu tháng (Slide 2 - Mục 1)
- $\text{ADD tồn đầu tháng} = \text{ADD tồn tại } W_{base}$
- $\text{ADD không ảnh hưởng CLDV đầu tháng} = \text{ADD không CLDV tại } W_{base}$
- $\text{ADD ảnh hưởng CLDV đầu tháng} = \text{ADD CLDV tại } W_{base}$
- $\text{Hỏng hóc ảnh hưởng CLDV đầu tháng (item)} = \text{Thiết bị CLDV tại } W_{base} = \text{ADD CLDV tại } W_{base}$

### 2.2. Số liệu phát sinh và khắc phục trong tháng (Slide 2 - Mục 2, 3, 4, 5)
- $\text{ADD phát sinh trong tháng} = \sum_{w=W_{start}}^{W_{end}} \text{ADD phát sinh}(w)$
- $\text{ADD khắc phục trong tháng} = \sum_{w=W_{start}}^{W_{end}} \text{ADD khắc phục}(w)$
- $\text{Hỏng hóc KPN trong tháng} = \sum_{w=W_{start}}^{W_{end}} \text{KPN}(w)$
- $\text{Hỏng hóc phát sinh trong tháng} = \text{ADD phát sinh trong tháng} + \text{Hỏng hóc KPN trong tháng}$
- Phân tích nguyên nhân ADD phát sinh (Mục 4.1, 4.2, 4.3):
  - $\text{Không đủ PTVT} \approx 70\% - 75\%$ tổng phát sinh (làm tròn nguyên).
  - $\text{Không đủ downtime} = \text{ADD phát sinh} - \text{Không đủ PTVT}$.
  - $\text{Không đủ nhân lực} = 0$.
- $\text{Item CLDV mở trong tháng} = \sum_{w=W_{start}}^{W_{end}} \text{Item mở}(w)$ (Slide 2 - Mục 4.4)
- $\text{Item CLDV đóng trong tháng} = \sum_{w=W_{start}}^{W_{end}} \text{Item đóng}(w)$ (Slide 3 - Mục 5.1)

### 2.3. Số liệu tồn đọng cuối tháng (Slide 3 - Mục 6)
- $\text{ADD tồn cuối tháng} = \text{ADD tồn tại } W_{end}$
- $\text{ADD không ảnh hưởng CLDV cuối tháng} = \text{ADD không CLDV tại } W_{end}$
- $\text{ADD ảnh hưởng CLDV cuối tháng} = \text{ADD CLDV tại } W_{end}$
- $\text{Hỏng hóc ảnh hưởng CLDV cuối tháng (item)} = \text{ADD CLDV cuối tháng}$
- $\text{Hỏng hóc ảnh hưởng CLDV cuối tháng (item) + ADD không ảnh hưởng CLDV} = \text{ADD tồn cuối tháng}$

### 2.4. Kiểm tra Định luật bảo toàn VAECO
Hai phương trình sau **bắt buộc phải cân bằng tuyệt đối (sai số = 0)**:
1. $\text{ADD tồn cuối tháng} = \text{ADD tồn đầu tháng} + \text{ADD phát sinh trong tháng} - \text{ADD khắc phục trong tháng}$
2. $\text{Item CLDV cuối tháng} = \text{Item CLDV đầu tháng} + \text{Item mở trong tháng} - \text{Item đóng trong tháng}$

### 2.5. KPI & Đánh giá kết quả (Slide 3 - Mục 7)
- $\text{KPI mục tiêu}: \text{Tra cứu tại dòng Tháng } M \text{ trong sheet } \text{HONG HOC PHAT SINH THANG} \text{ (cột Mục tiêu hàng tháng, ví dụ T10 là 120)}$.
- $\text{Thay đổi ADD}: \text{ADD tồn cuối tháng} - \text{ADD tồn đầu tháng}$.
- $\text{Thay đổi item CLDV}: \text{Item CLDV cuối tháng} - \text{Item CLDV đầu tháng}$.
- $\text{Đánh giá tháng}: \text{Đạt (nếu ADD tồn cuối } \le \text{KPI}) \text{ hoặc Chưa đạt (nếu ADD tồn cuối } > \text{KPI)}$.

---

## 3. Quy Tắc Đồng Bộ Vào File `SO LIEU BAO CAO THANG.xlsx`

File Excel tháng cần cập nhật tại các vị trí:
1. **Sheet `ADD DONG MO THEO THÁNG`**:
   - Dòng `Tháng M` (bảng trên): Điền `Item mở`, `Item đóng`, `Item tồn`.
   - Dòng `Tháng M` (bảng dưới - dòng 24-32): Điền số tồn Item CLDV theo 4 đội tàu `A321`, `A350`, `B787`, `A320` lấy từ tuần chốt $W_{end}$.
2. **Sheet `HONG HOC PHAT SINH THANG`**:
   - Dòng `TM` (bảng trên - dòng 2-20): Điền `Hỏng hóc phát sinh`, `Hỏng hóc KPN`, `ADD tồn trước 2025`.
   - Dòng `TM` (bảng dưới - dòng 29-48): Điền `ADD tồn cuối tháng`, `ADD khắc phục trong tháng`, `Hỏng hóc ảnh hưởng CLDV tồn`.

---

## 4. Quy Tắc Sao Chép Từ Báo Cáo Tuần Sang PPTX (Slide 5, 6, 7, 8)

Lấy trực tiếp từ file Word báo cáo tuần chốt ($W_{end}$):
- **Slide 5 (Đánh giá các item CLDV)**: Lấy nguyên vẹn **Bảng 1 (Table 1)** của Báo cáo tuần $W_{end}$. Chuẩn hóa đánh giá ADD tồn và Item CLDV sang mức tháng $M$ so với tháng $M-1$.
- **Slide 6 (Kết quả thực hiện kế hoạch tháng)**: Lấy từ **Bảng 2 (Table 2)** của Báo cáo tuần $W_{end}$ để đánh giá tiến độ kế hoạch tháng $M$.
- **Slide 7 (Các phát sinh lưu ý trong tháng)**: Lấy từ **Bảng 3 (Table 3)** của Báo cáo tuần $W_{end}$ (sự vụ nổi bật, oven hỏng, leak...). Tự động chuẩn hóa cột STT và ngày chốt cuối tháng.
- **Slide 8 (Kế hoạch thực hiện tháng tới)**: Lấy từ **Bảng 4 (Table 4)** của Báo cáo tuần $W_{end}$ để lập kế hoạch cho tháng $M+1$.

---

## 5. Quy Chuẩn Trình Bày & Định Dạng Hiển Thị PPTX

- **Font chữ thống nhất**: Bắt buộc **100% Times New Roman** cho toàn bộ văn bản, tiêu đề, số trang và bảng biểu. Thiết lập đồng bộ 3 thuộc tính OpenXML (`latin`, `ea`, `cs`) và `altLang="vi-VN"`.
- **Căn chỉnh lưới biểu đồ Slide 4**: Lưới 2x2 đối xứng (`width = 5.350.000`, `height = 2.800.000`), khoảng cách lề và khe hở đều đặn, không chạm đáy slide.
- **Căn chỉnh bảng Slide 5 (Đánh giá CLDV)**: Khổ bảng tối ưu `width = 11.400.000`, `left = 400.000`, `top = 650.000`, cỡ chữ `8.5 pt` (tiêu đề `9 pt`), lề ô nhỏ gọn `1.5 pt` x `3 pt`, giãn dòng `1.05`, đảm bảo hiển thị trọn vẹn 14 dòng không bị tràn ra ngoài trang chiếu.
- **An toàn ghi file**: Bắt ngoại lệ `PermissionError` khi kỹ sư đang mở file PPTX trên mạng để tự động lưu sang file bổ trợ `... (Can chinh).pptx` và luôn đồng bộ bản lưu cục bộ trong workspace `THANG <M>/`.
