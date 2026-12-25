# LAB 5 – Ứng dụng bảo mật

Hoàn chỉnh bốn bài thực hành 5.5.1–5.5.4, trang 155–170.

## Base64
Mở terminal tại lab-05:
```powershell
py .\base64\encrypt.py
py .\base64\decrypt.py
```
Dữ liệu UTF-8 được lưu vào base64/data.txt. Base64 chỉ là mã hóa biểu diễn, không phải bảo mật.

## SSL
Đảm bảo OpenSSL có sẵn. Từ lab-05, chạy:
```powershell
.\ssl\certificates\make-cert.bat
```
Chương trình tạo server-cert.crt và server-key.key (không ghi đè nếu đã có cả hai).
Không chia sẻ server-key.key. Cả khóa riêng và chứng chỉ sinh tại máy đều được bỏ qua trong Git để mỗi máy tạo một cặp mới. Bản ZIP không mang theo cặp chứng chỉ cũ; hãy tạo mới trước khi chạy SSL. Nếu cần tạo lại, sao lưu cả hai file cũ ở nơi riêng trước rồi chạy lại BAT.

Mở 3 terminal tại lab-05:
1. `py .\ssl\server.py`
2. `py .\ssl\client.py`
3. `py .\ssl\client.py`

Nhập tin nhắn ở Client 1: Server ghi nhận và gửi tới Client 2. Thử ngược lại.
Nhập /quit để thoát Client. Ctrl+C để dừng Server.
Chứng chỉ tự ký được tin cậy trực tiếp tại Client; không cài vào kho chứng chỉ hệ điều hành.
Chỉ sử dụng trên máy cục bộ cho mục đích học tập. Không phải dịch vụ chat production.

## Git
Giữ .gitignore của repository và file .gitignore bổ sung trong lab-05.
Không commit private key. Chạy git status và git ls-files "*server-key.key" để kiểm tra.

## Blockchain (5.5.3, trang 162–167)
Tại lab-05: `py .\blockchain\test_blockchain.py`
Block #1 là genesis, Block #2 có 4 giao dịch, proof là 533.
Kết quả: Is Blockchain Valid: True; Is Tampered Blockchain Valid: False.
Đây là mô hình học tập, không phải blockchain phân tán thực tế.

## Giấu tin trong ảnh (5.5.4, trang 167–170)
Tại lab-05:
```powershell
cd img-hidden
py -m pip install -r requirements.txt
py encrypt.py image.jpg "HUTECH - Xin chào"
py decrypt.py encoded_image.png
py decrypt.py image.jpg
```
Ảnh mẫu image.jpg là gradient tổng hợp để thử nghiệm. Có thể thay bằng ảnh cá nhân.
Ảnh đích PNG không nén mất dữ liệu. Header độ dài và CRC32 giúp đọc chính xác UTF-8 và phát hiện dữ liệu hỏng, thay cho dấu kết thúc không nhất quán trong giáo trình.
Giấu tin LSB không phải mã hóa bảo mật. Pillow được sử dụng, cryptography được giữ trong requirements theo giáo trình nhưng không được import trong bài này.

## Nộp bài
Bản sạch không gồm thư mục SSL trùng, cache Python, cặp khóa/chứng chỉ cũ hoặc ảnh encoded_image.png đã sinh. Chạy bài 5.5.4 để tạo lại ảnh đầu ra. Giữ các file .gitignore của repo. Trước khi commit, kiểm tra git ls-files "*server-key.key" và git log --all -- lab-05/ssl/certificates/server-key.key; nếu đã theo dõi hoặc từng commit, xử lý trước khi push.
