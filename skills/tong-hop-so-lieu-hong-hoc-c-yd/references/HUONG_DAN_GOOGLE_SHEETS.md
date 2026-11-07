# Hướng Dẫn Cấu Hình Google Sheets Service Account

Để script tự động lấy dữ liệu **ADD ITEM CLDV** từ Google Sheets (state=open), cần thực hiện 1 lần duy nhất:

---

## Bước 1: Tạo Google Cloud Project & Service Account

1. Truy cập [Google Cloud Console](https://console.cloud.google.com).
2. Tạo **New Project** (hoặc dùng project hiện có).
3. Vào **APIs & Services → Enable APIs** → Bật:
   - **Google Sheets API**
   - **Google Drive API**
4. Vào **APIs & Services → Credentials → Create Credentials → Service Account**.
5. Đặt tên, nhấn **Create** → skip các bước phân quyền → **Done**.
6. Click vào Service Account vừa tạo → tab **Keys → Add Key → JSON**.
7. File JSON sẽ tự download về máy.

---

## Bước 2: Đặt file JSON vào thư mục Skill

Đổi tên file JSON vừa download thành:
```
service_account.json
```
Đặt vào thư mục:
```
%USERPROFILE%\.gemini\config\plugins\vaeco-citpd-plugin\skills\tong-hop-so-lieu-hong-hoc-c-yd\service_account.json
```

---

## Bước 3: Share Google Sheets với Service Account

1. Mở file JSON, tìm trường `"client_email"`, ví dụ:
   ```
   vaeco-report@my-project.iam.gserviceaccount.com
   ```
2. Mở Google Sheets:
   `https://docs.google.com/spreadsheets/d/1h--7S7f4idpAiwg2Vsia-09dCJyeV0mZOC8K3rZ5gGY`
3. Nhấn **Share** → Paste email của Service Account → **Viewer** → **Send**.

---

## Kiểm tra kết nối

Chạy lệnh sau trong terminal để kiểm tra:
```powershell
python "%USERPROFILE%\.gemini\config\plugins\vaeco-citpd-plugin\skills\tong-hop-so-lieu-hong-hoc-c-yd\scripts\build_tong_hop_report.py" --help
```

> [!IMPORTANT]
> File `service_account.json` chứa private key - **không commit lên Git** hay chia sẻ công khai. 
> Thêm vào `.gitignore` nếu dùng Git: `service_account.json`
