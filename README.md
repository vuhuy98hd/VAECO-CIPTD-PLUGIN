# VAECO Aviation Engineering Skills Plugin

Plugin tích hợp toàn diện các kỹ năng tự động hóa nghiệp vụ kỹ thuật hàng không cho **Google Antigravity**, được phát triển chuyên biệt cho **Chi nhánh Bảo dưỡng Nội thất máy bay (CiTPD - VAECO)**.

---

## 📦 Danh Sách Kỹ Năng Tích Hợp (Skills)

### 1. `tong-hop-so-lieu-hong-hoc-c-yd`
- **Chức năng:** 
  - Thay thế macro VBA cũ, tự động chuẩn hóa **12 cột tiêu chuẩn** cho các file thô AMOS (`ADD CLOSED`, `ADD PHAT SINH`, `ADD TON DONG`, `FINDING`, `KPN CAB`).
  - Tự động tra cứu `AC Type` (108 tàu bay hoặc file nội bộ mạng LAN).
  - Phân loại chính xác cột thứ 13 **`PHAN KHOANG`** (Khoang C, Khoang YD, Khoang Y, Cockpit) theo danh mục mã `@MPS` và rules vùng cabin.
- **Thư mục:** `skills/tong-hop-so-lieu-hong-hoc-c-yd/`

### 2. `phan-to-hong-hoc-kpn`
- **Chức năng:**
  - Phân loại chuyên môn hỏng hóc nội thất cabin từ dữ liệu `KPN CAB`, `FINDING CAB`, `FINDING NRC`.
  - Tự động xác định tổ phụ trách (Tổ Ghế, Tổ Composite, Tổ Thiết Bị Buồng Lái...) dựa trên bộ quy tắc chuyên sâu trong `rules_config.json`.
  - Xuất báo cáo có giải trình lý do và quy tắc áp dụng.
- **Thư mục:** `skills/phan-to-hong-hoc-kpn/`

### 3. `tao-chi-so-hong-hoc-thang`
- **Chức năng:**
  - Tự động kiểm tra tính đầy đủ/hợp lệ của 4 file đầu vào hàng tháng.
  - Chuẩn hóa 12 cột, chạy phân tổ KPN, trích xuất phát sinh & tồn đọng từ `ALL ADD`.
  - Kế thừa tồn đầu tháng và kết xuất hoàn chỉnh file báo cáo `CHI SO HONG HOC - T<x> - CT.xlsx` với 100% công thức `SUM`, định dạng màu sắc theo chuẩn Chi nhánh.
- **Thư mục:** `skills/tao-chi-so-hong-hoc-thang/`

### 4. `bao-cao-tuan-to-chuyen-mon`
- **Chức năng:**
  - Tự động đồng bộ số liệu tuần từ Google Sheets (sheet `MAIN1`) về file Excel theo định luật bảo toàn VAECO (`Thiết bị CLDV = ADD CLDV`).
  - Sinh file Word báo cáo tuần chuyên môn (Tổ Galley - Lavatory): Bảng 0 (21 chỉ số), Bảng 1 (phân rã 4 đội tàu A321, A350, B787, A320 kèm bản nháp gợi ý theo Cách A), Bảng 5 (kế hoạch tuần tới) và cập nhật trực tiếp 4 biểu đồ 6 tuần gần nhất.
- **Thư mục:** `skills/bao-cao-tuan-to-chuyen-mon/`

---

## 🚀 Hướng Dẫn Cài Đặt

### Cách 1: Trên máy phát triển (Dev)
1. Chạy file `Cai_Dat_Plugin.bat` (nhấp đúp chuột).
2. Script sẽ tự động tạo một liên kết (Directory Junction) từ thư mục này sang:
   `%USERPROFILE%\.gemini\config\plugins\vaeco-skills-plugin`
3. Khởi động lại **Google Antigravity**. Plugin sẽ lập tức xuất hiện trong danh sách plugin hoạt động.

### Cách 2: Triển khai cho đồng nghiệp qua GitHub
1. Mở Terminal/CMD trên máy đồng nghiệp:
   ```bash
   git clone <URL_REPO_GITHUB_CUA_BAN> "%USERPROFILE%\.gemini\config\plugins\vaeco-skills-plugin"
   ```
2. Khởi động lại Antigravity.

---

## 🔄 Hướng Dẫn Đẩy Lên GitHub & Đồng Bộ

### 1. Đưa lên GitHub lần đầu (Chủ sở hữu):
```bash
cd "F:\ANTIGRAVITY PROJECT\00. VAECO SKILLS PLUGIN"
git init
git add .
git commit -m "Initial commit: VAECO skills plugin v1.0.0"
git branch -M main
git remote add origin https://github.com/<tai-khoan>/<ten-repo-private>.git
git push -u origin main
```
*(Lưu ý: Luôn để chế độ **Private Repository** để bảo mật dữ liệu nội bộ VAECO).*

### 2. Cập nhật khi có phiên bản mới:
- **Người phát triển:** Sửa code, sau đó `git add .`, `git commit -m "Cập nhật ..."` và `git push`.
- **Người sử dụng/Đồng nghiệp:** Nhấp đúp vào file `Cap_Nhat_Plugin.bat` (hoặc chạy `git pull`).

---

## 💡 Cách Sử Dụng Trong Chat Với Trợ Lý AI
Khi plugin đã được kích hoạt, anh chỉ cần yêu cầu tự nhiên:
- *"Xử lý số liệu hỏng hóc tháng 9 trong thư mục D:\BaoCaoThang9 giúp tôi"*
- *"Tạo báo cáo chỉ số hỏng hóc tháng 10 từ các file trong thư mục này"*
- *"Phân tổ các dòng hỏng hóc trong file KPN CAB đính kèm"*
