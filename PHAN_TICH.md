# Phân tích và thiết kế: giá cổ phiếu SSI

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Thêm giá phiên mới | Giá đóng cửa (str) | Đã thêm phiên (n). | Ngoài 1.000 đến 10.000.000 hoặc không phải số nguyên: Lỗi: Giá phải là số nguyên từ 1.000 đến 10.000.000 |
| 2. Xem k phiên gần nhất | Số phiên k (str) | Danh sách giá k phiên gần nhất và dòng Trung bình (m) phiên: (giá) | k lớn hơn số phiên lấy tất cả; list rỗng báo Chưa có dữ liệu phiên nào.; k không phải số nguyên dương: Lỗi: Số phiên phải là số nguyên dương |
| 3. Thời điểm mua bán tốt nhất | Chọn 3 (str) | Mua phiên (a), bán phiên (b): lãi (tiền) mỗi cổ phiếu. | Rỗng, 1 phiên hoặc giá giảm dần: Không có cách mua bán nào có lãi. Cùng lãi chọn bán sớm nhất rồi mua sớm nhất; 500000 phiên dưới 1 giây |
| 4. Đo hiệu năng | Chọn 4 (str) | Bảng thời gian best_trade (ms) và getsizeof (byte) với 50000, 100000, 200000 phiên | Không có |
| 5. Thoát | Chọn 5 (str) | Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt! | Không có |
| Chọn menu sai | Lựa chọn ngoài 1 đến 5 (str) | Không có | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình

1. Khởi tạo danh sách 10 phiên mẫu FPT bằng make_prices().
2. Lặp vô hạn: in menu chính và đọc lựa chọn từ 1 đến 5.
3. Chọn 1: nhập giá, gọi add_price() kiểm tra từ 1.000 đến 10.000.000 và thêm vào cuối list, in số phiên mới.
4. Chọn 2: đọc k nguyên dương bằng parse_positive_int(), gọi recent_average() rồi in các giá gần nhất cùng giá trung bình làm tròn xuống.
5. Chọn 3: gọi best_trade() duyệt một lượt để in phiên mua, phiên bán, mức lãi hoặc báo không có cách mua bán có lãi.
6. Chọn 4: gọi benchmark() với 50.000, 100.000, 200.000 phiên rồi in bảng thời gian, tỉ lệ tăng và getsizeof.
7. Chọn 5: in lời lưu ý và thoát. Mọi ValueError được bắt để in Lỗi: kèm thông báo rồi quay lại menu.

## 3. Thử mọi cặp và một lượt duyệt

| Cách | Số phép so sánh | Big-O | Ước tính 500.000 phiên |
|---|---|---|---|
| Thử mọi cặp | n(n - 1) / 2 phép so sánh cặp | Thời gian O(n^2), bộ nhớ phụ O(1) | Khoảng 125 tỷ cặp, mất hàng giờ (không chạy xong) |
| Một lượt | 2(n - 1) phép so sánh (lãi và giá thấp nhất) | Thời gian O(n), bộ nhớ phụ O(1) | Đo thực tế khoảng 41.44 ms (dưới 0.05 giây) |

Chạy tay trên 10 phiên mẫu:

| Phiên | Giá | Phiên thấp nhất đến đây | Lãi tốt nhất |
|---|---|---|---|
| 1 | 97500 | Phiên 1 (97500) | Chưa có |
| 2 | 98200 | Phiên 1 (97500) | Mua 1, bán 2, lãi 700 |
| 3 | 96800 | Phiên 3 (96800) | Mua 1, bán 2, lãi 700 |
| 4 | 95400 | Phiên 4 (95400) | Mua 1, bán 2, lãi 700 |
| 5 | 99100 | Phiên 4 (95400) | Mua 4, bán 5, lãi 3700 |
| 6 | 101300 | Phiên 4 (95400) | Mua 4, bán 6, lãi 5900 |
| 7 | 100200 | Phiên 4 (95400) | Mua 4, bán 6, lãi 5900 |
| 8 | 102800 | Phiên 4 (95400) | Mua 4, bán 8, lãi 7400 |
| 9 | 101900 | Phiên 4 (95400) | Mua 4, bán 8, lãi 7400 |
| 10 | 103500 | Phiên 4 (95400) | Mua 4, bán 10, lãi 8100 |

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo: Python 3.14.4, Windows AMD64.

| n | best_trade (ms) | getsizeof (byte) |
|---|---|---|
| 50.000 | 4.03 | 444376 |
| 100.000 | 7.93 (x2.0) | 800984 (x1.8) |
| 200.000 | 14.54 (x1.8) | 1624056 (x2.0) |

Nhận xét khi n gấp đôi: thời gian best_trade tăng khoảng 1.8 đến 2.0 lần, khớp với độ phức tạp tuyến tính O(n); getsizeof tăng khoảng 1.8 đến 2.0 lần (hơi lệch 2.0 vì mảng động list trong Python cấp phát dư theo từng bậc dung lượng).

sys.getsizeof của list giá không tính bộ nhớ của các số nguyên bên trong; nó chỉ đo kích thước phần đầu của đối tượng list cộng với mảng con trỏ trỏ tới các phần tử (8 byte mỗi ô trên máy 64 bit, kể cả các ô dự phòng chưa dùng).
