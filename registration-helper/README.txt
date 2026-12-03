RIOT GAMING — Registration Helper (Windows 10)

Tính năng:
- Tạo tên người dùng và mật khẩu ngẫu nhiên.
- Mở trang đăng ký Riot trong Chromium do Playwright quản lý.
- Chỉ tự điền các trường có thuộc tính tên người dùng rõ ràng và các ô password đang hiển thị.
- Lưu thông tin vào CSV theo thao tác của người dùng.

Giới hạn:
- Công cụ chỉ hỗ trợ từng lượt đăng ký có người dùng giám sát.
- Không tự gửi biểu mẫu, không vượt CAPTCHA, không xác minh email thay người dùng.
- Riot có thể thay đổi giao diện/thuộc tính trường; khi không nhận diện chắc chắn, hãy nhập thủ công.
- CSV lưu mật khẩu dạng văn bản thuần. Bảo vệ file và không chia sẻ nó.

Cài đặt:
1. Cài Python 3.10+ (đánh dấu Add Python to PATH).
2. Giải nén thư mục.
3. Chạy install.bat.
4. Chạy run.bat.

Đóng gói EXE:
- Chạy build_exe.bat.
- File thực thi sẽ nằm trong dist\RiotGamingHelper.exe.
- Playwright Chromium cần được cài riêng bằng lệnh trong install.bat; bản EXE vẫn cần browser runtime trên máy.
