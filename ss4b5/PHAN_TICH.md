# Phân tích và thiết kế: lịch sử ví ZaloPay

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem số dư | Danh sách giao dịch | Số dư, cách tính và số giao dịch | Lịch sử dài dùng vòng lặp |
| Nạp hoặc chi | Loại giao dịch và số tiền dạng chuỗi | Mã giao dịch và số dư mới | Loại sai, số tiền sai hoặc số dư không đủ |
| Nạp lịch sử dài | Không có | Thêm 20.000 giao dịch giả lập | Không có |
| Đo hai cách tính | Không có | Thời gian đệ quy, vòng lặp và thử 5.000 giao dịch | Đệ quy gặp RecursionError |
| Thoát | Lựa chọn menu dạng chuỗi | Báo đăng xuất và kết thúc | Lựa chọn ngoài khoảng từ 1 đến 5 |

## 2. Luồng chương trình

Tạo lịch sử mẫu rồi lặp menu. Chức năng số dư tự chọn cách tính theo độ dài. Nạp hoặc chi kiểm tra dữ liệu trước khi thêm giao dịch. Chức năng đo in thời gian hai cách. Lỗi được báo và menu tiếp tục chạy.

## 3. Call stack của net_rec

Hình call stack với 3 giao dịch:

net_rec(txs, 0) gọi net_rec(txs, 1)
net_rec(txs, 1) gọi net_rec(txs, 2)
net_rec(txs, 2) gọi net_rec(txs, 3)
net_rec(txs, 3) trả về không rồi các lời gọi kết thúc lần lượt

Số khung cùng lúc với n giao dịch, bộ nhớ phụ:

Có n cộng 1 khung tính cả trường hợp cơ sở. Bộ nhớ phụ là O của n.

sys.getrecursionlimit() trên máy của bạn:

Python 3.14.5 có giới hạn 1000. Với 5.000 giao dịch, lời gọi vượt giới hạn trước khi chạm trường hợp cơ sở nên gây RecursionError.

## 4. Đệ quy và vòng lặp

Phiên bản Python, máy đo:

Python 3.14.5. Đo bằng timeit với 20 lần gọi cho mỗi cỡ dữ liệu.

| n | Đệ quy (ms) | Vòng lặp (ms) |
|---|---|---|
| 200 | 0.901 | 0.215 |
| 400 | 2.610 | 0.422 |
| 800 | 4.268 | 1.133 |

| Tiêu chí | Đệ quy | Vòng lặp |
|---|---|---|
| Thời gian | Tăng theo số giao dịch | Thấp hơn trong phép đo |
| Bộ nhớ phụ | O của n do khung gọi hàm | O của 1 |
| An toàn với lịch sử dài | Có thể vượt giới hạn đệ quy | Không phụ thuộc độ sâu đệ quy |

Vì sao không tăng giới hạn đệ quy:

Lịch sử lớn vẫn có thể vượt giới hạn mới và chiếm nhiều ngăn xếp. Vòng lặp xử lý lịch sử dài an toàn hơn.
