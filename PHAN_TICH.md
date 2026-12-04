# Phân tích và thiết kế: lịch sử ví ZaloPay

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem số dư và khoản chi lớn nhất | Không | Số dư hiện tại, phương pháp tính và khoản chi lớn nhất | Không có khoản chi thì không hiển thị khoản chi lớn nhất |
| 2. Nạp hoặc chi | Loại giao dịch (`str`), số tiền (`str`) | Mã giao dịch mới và số dư sau giao dịch | `Loại phải là NAP hoặc CHI`; `Số tiền phải là số nguyên dương`; `Số dư không đủ: còn ...` |
| 3. Nạp lịch sử dài | Không | Thông báo đã nạp lịch sử 20.006 giao dịch | Không |
| 4. Đo đệ quy và vòng lặp | Không | Bảng thời gian thực hiện với n = 200, 400, 800 và kết quả thử đệ quy với 5.000 giao dịch | Có thể gặp `RecursionError` khi lịch sử quá dài |
| 5. Thoát | Không | Thông báo đăng xuất ví | Không |

## 2. Luồng chương trình

1. Khởi tạo lịch sử giao dịch mẫu gồm 6 giao dịch.
2. Hiển thị menu chức năng từ 1 đến 5.
3. Nhận lựa chọn của người dùng.
4. Kiểm tra lựa chọn:
- Chọn 1: Tính số dư và tìm khoản chi lớn nhất.
- Chọn 2: Nhập loại giao dịch và số tiền, kiểm tra dữ liệu rồi thêm giao dịch.
- Chọn 3: Tạo thêm 20.000 giao dịch giả lập.
- Chọn 4: Đo thời gian chạy của đệ quy và vòng lặp, kiểm tra lỗi đệ quy quá sâu.
- Chọn 5: Thoát chương trình.
- Lựa chọn khác: In thông báo không hợp lệ và quay lại menu.
5. Tiếp tục hiển thị menu cho đến khi người dùng chọn 5.

## 3. Call stack của net_rec

Hình call stack với 3 giao dịch:

```bash
    GỌI HÀM
              |
              v
    net_rec(txs, 0)
       Giao dịch ZP001
              |
              v
    net_rec(txs, 1)
       Giao dịch ZP002
              |
              v
    net_rec(txs, 2)
       Giao dịch ZP003
              |
              v
    net_rec(txs, 3)
       Điều kiện dừng: trả về 0
              |
              v
          TRẢ KẾT QUẢ
              |
    net_rec(txs, 2) = -120000
              |
    net_rec(txs, 1) = -165000
              |
    net_rec(txs, 0) = 335000
```

Số khung cùng lúc với n giao dịch, bộ nhớ phụ:
- Có tối đa n + 1 khung lời gọi hàm, tính cả lời gọi tại điều kiện dừng.
- Bộ nhớ phụ: O(n) do mỗi lời gọi đệ quy cần một khung trên call stack.

sys.getrecursionlimit() trên máy của bạn: 1000

## 4. Đệ quy và vòng lặp

Phiên bản Python, máy đo: 3.12.10 - Windows-11-10.0.26300-SP0

| n | Đệ quy (ms) | Vòng lặp (ms) |
|---|---|---|
| 200 | 0.066 | 0.021 |
| 400 | 0.107 | 0.014 |
| 800 | 0.336 | 0.082 |

| Tiêu chí | Đệ quy | Vòng lặp |
|---|---|---|
| Thời gian | Có thể chậm hơn do phải tạo nhiều lời gọi hàm | Thường nhanh hơn do không phải tạo khung lời gọi hàm |
| Bộ nhớ phụ | `O(n)` do sử dụng call stack | `O(1)` do chỉ sử dụng biến tích lũy |
| An toàn với lịch sử dài | Có thể gặp `RecursionError` khi số giao dịch quá lớn | An toàn hơn, xử lý được lịch sử dài mà không phụ thuộc vào độ sâu đệ quy |

Vì sao không tăng giới hạn đệ quy?

- Không nên tăng giới hạn đệ quy chỉ để xử lý lịch sử giao dịch lớn vì:
- Mỗi lần gọi đệ quy cần sử dụng thêm bộ nhớ cho một khung trên call stack.
- Tăng giới hạn quá cao có thể khiến chương trình sử dụng nhiều bộ nhớ và gây tràn ngăn xếp.
- Lịch sử giao dịch dài có thể được xử lý bằng vòng lặp mà không cần gọi hàm đệ quy nhiều lần.