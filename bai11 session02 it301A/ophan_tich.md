## Phân tích và thiết kế giải pháp (`PHAN_TICH.md`)

### 1. Phân tích Input / Output và các bẫy dữ liệu
- `discounted_price(price, percent)`:
  - Đầu vào: `price` (`int`, giá niêm yết tính theo đồng), `percent` (`int`, phần trăm giảm).
  - Trường hợp thường: trả về `int` là giá sau giảm đã làm tròn xuống nghìn đồng và không thấp hơn `1000`.
  - Bẫy 1 (`percent` ngoài `1..90`, ví dụ `0`, `91`, `95`, `-5`): báo `ValueError("Phần trăm giảm phải từ 1 đến 90.")`.
  - Bẫy 2 (Làm tròn xuống): `99000` giảm `15%` -> `84150` -> `84000`.
  - Bẫy 3 (Giá sàn `1000`): `1500` giảm `15%` -> `1275` -> làm tròn xuống `1000` -> giữ `1000`; mức giảm ra `0` cũng nâng lên `1000`.
  - Bẫy 4 và 5: không tạo/sửa list vì chỉ xử lý một giá trị đơn.

- `apply_discount_in_place(prices, percent)`:
  - Đầu vào: `prices` (`list[int]`), `percent` (`int`).
  - Trường hợp thường: sửa trực tiếp các phần tử của `prices` thành giá sau giảm và trả về `None`.
  - Bẫy 1 (`percent` sai): báo `ValueError("Phần trăm giảm phải từ 1 đến 90.")`.
  - Bẫy 5 (Dùng kết quả trả về / list rỗng): trả về `None` nên không gán đè `prices = apply_discount_in_place(...)`; với `[]` thì giữ `[]` và trả về `None`.

- `discounted_copy(prices, percent)`:
  - Đầu vào: `prices` (`list[int]`), `percent` (`int`).
  - Trường hợp thường: tạo và trả về `list[int]` mới chứa giá sau giảm theo đúng thứ tự; `prices` giữ nguyên.
  - Bẫy 1 (`percent` sai): báo `ValueError("Phần trăm giảm phải từ 1 đến 90.")`.
  - Bẫy 4 (Không làm hỏng giá gốc): tạo list mới riêng biệt, không trỏ chung vào list gốc.
  - Bẫy 5 (List rỗng): trả về `[]`, `prices` vẫn là `[]`.

- `total_after_discount(prices, percent)`:
  - Đầu vào: `prices` (`list[int]`), `percent` (`int`).
  - Trường hợp thường: trả về `int` là tổng giá sau giảm của các sản phẩm, không tạo list mới.
  - Bẫy 1 (`percent` sai): báo `ValueError("Phần trăm giảm phải từ 1 đến 90.")`.
  - Bẫy 5 (List rỗng): trả về `0`.

### 2. Công thức làm tròn xuống đến nghìn đồng bằng số nguyên và kiểm tra
- Giá chưa làm tròn tính bằng số nguyên: `raw = price * (100 - percent) // 100` (hoặc gộp chia `1000`: `(price * (100 - percent)) // 100000 * 1000`).
- Làm tròn xuống đến nghìn đồng: `rounded = (raw // 1000) * 1000`.
- Áp dụng giá sàn `1000`: `max(1000, rounded)`.
- Kiểm tra với giảm `15%` (`100 - 15 = 85`):
  - `259000`: `raw = 259000 * 85 // 100 = 220150` -> `(220150 // 1000) * 1000 = 220000` -> `max(1000, 220000) = 220000`.
  - `99000`: `raw = 99000 * 85 // 100 = 84150` -> `(84150 // 1000) * 1000 = 84000` -> `max(1000, 84000) = 84000`.
  - `1500`: `raw = 1500 * 85 // 100 = 1275` -> `(1275 // 1000) * 1000 = 1000` -> `max(1000, 1000) = 1000`.

### 3. Trạng thái list và biến sau khi gọi các hàm 2.2 đến 2.4
- Sau `apply_discount_in_place(prices, percent)`:
  - Chỉ có 1 list trong bộ nhớ (chính là list `prices` ban đầu, đã được cập nhật giá mới tại chỗ). Biến `prices` trỏ tới list này.
- Sau `new_list = discounted_copy(prices, percent)`:
  - Có 2 list trong bộ nhớ. Biến `prices` trỏ tới list giá gốc không đổi; biến `new_list` trỏ tới list mới chứa giá sau giảm.
- Sau `total = total_after_discount(prices, percent)`:
  - Chỉ có 1 list trong bộ nhớ (list `prices` ban đầu, giữ nguyên). Biến `prices` trỏ tới list đó; `total` là một số nguyên (`int`), không tạo list mới.

### 4. Kiểm tra `percent` trong `discounted_price` và tính an toàn khi lỗi
- Với gian hàng `200.000` sản phẩm, trong `discounted_copy`, nếu gọi `discounted_price` cho từng phần tử thì phép kiểm tra `percent` chạy `200.000` lần (nếu kiểm tra `percent` ngay từ đầu hàm bao bọc trước vòng lặp thì chỉ chạy `1` lần). Trong cả hai trường hợp, phép kiểm tra là $O(1)$ mỗi lần nên không làm đổi Big-O tổng thể.
- Nếu kiểm tra `percent` ở đầu `apply_discount_in_place` (trước khi sửa phần tử nào), khi `percent` sai hàm sẽ raise `ValueError` ngay lập tức và không để lại list bị giảm giá một nửa. Ngược lại, nếu để lỗi xảy ra giữa vòng lặp mà không kiểm tra trước, các phần tử đầu đã bị ghi đè.

### 5. Độ phức tạp thời gian và bộ nhớ phụ theo $n$
- `discounted_price(price, percent)`: Thời gian $O(1)$, bộ nhớ phụ $O(1)$.
- `apply_discount_in_place(prices, percent)`: Thời gian $O(n)$, bộ nhớ phụ $O(1)$ (sửa tại chỗ, không tạo list mới).
- `discounted_copy(prices, percent)`: Thời gian $O(n)$, bộ nhớ phụ $O(n)$ (tạo list kết quả gồm $n$ phần tử).
- `total_after_discount(prices, percent)`: Thời gian $O(n)$, bộ nhớ phụ $O(1)$ (chỉ cộng dồn biến tổng).
- Với gian hàng `200.000` sản phẩm, chỉ `discounted_copy` tạo thêm `200.000` phần tử.
- Màn hình "Áp dụng" không dùng `discounted_copy` rồi gán đè vì tạo thêm một list `200.000` phần tử tốn thêm bộ nhớ $O(n)$ trước khi list cũ được thu gom rác, không đáp ứng yêu cầu không tạo thêm list khi áp dụng cho gian hàng lớn.