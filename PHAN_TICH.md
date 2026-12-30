# Phân tích và thiết kế: bảng kê bưu phẩm Viettel Post

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| --- | --- | --- | --- |
| 1. Xem bưu cục | Menu `"1"` (`str`) | In `<k>. <tên bưu cục>: <số bưu phẩm> bưu phẩm` cho từng bưu cục | Không làm thay đổi dữ liệu gốc |
| 2. Nhận bưu phẩm | Menu `"2"`, bưu cục số (`str` → `int` `1..k`), mã (`str`, `VP` + 4 chữ số), giờ (`str`, `HH:MM` `06:00..21:00`) | Thêm `(giờ, mã)` vào cuối bưu cục, in `Đã nhận <MÃ> tại bưu cục <tên>` | Kiểm tra theo đúng thứ tự (Bẫy 4):<br>1. Bưu cục sai → `Lỗi: Bưu cục phải từ 1 đến <k>`<br>2. Mã sai dạng → `Lỗi: Mã bưu phẩm phải có dạng VP và 4 chữ số`<br>3. Trùng mã → `Lỗi: Mã bưu phẩm đã có: <mã>`<br>4. Giờ sai → `Lỗi: Giờ phải có dạng HH:MM từ 06:00 đến 21:00`<br>5. Giờ sớm hơn bưu phẩm cuối → `Lỗi: Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục (<giờ>)` |
| 3. Bảng kê chung | Menu `"3"` (`str`) | In từng dòng `<k>. <giờ> \| <mã>` đã trộn theo giờ tăng dần, cuối cùng in `Tổng <n> bưu phẩm, <c> phép so sánh` | Bẫy 1 (cùng giờ): bưu cục đứng trước đi trước (`VP1001` trước `VP1002`); Bẫy 2: không/rỗng → bảng kê rỗng, `0` phép so sánh; 1 bưu cục → trả list mới; Bẫy 3: không sửa danh sách các bưu cục; Bẫy 5: 20 bưu cục, 40.000 bưu phẩm ≤ 3 giây, không dùng `sort()`/`sorted()` |
| 4. Khung giờ | Menu `"4"`, giờ bắt đầu & giờ kết thúc (`str`, `HH:MM` `06:00..21:00`) | In các bưu phẩm có `start <= giờ <= end` (tính cả 2 đầu) theo thứ tự bảng kê chung; nếu không có → `Không có bưu phẩm trong khung giờ này` | Giờ sai dạng/ngoài `06:00..21:00` → `Lỗi: Giờ phải có dạng HH:MM từ 06:00 đến 21:00`; giờ bắt đầu > giờ kết thúc → `Lỗi: Giờ bắt đầu không được muộn hơn giờ kết thúc` |
| 5. Thoát | Menu `"5"` (`str`) | `Tạm biệt!` rồi dừng | Menu chính ngoài `"1"`–`"5"` → `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. **Khởi tạo:** Tạo danh sách gốc `offices = make_offices()` (3 bưu cục, mỗi bưu cục đã xếp sẵn theo giờ nhận).
2. **Vòng lặp chính (`while True`):**
   - Gọi `show_menu()` in menu 5 chức năng, đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
   - **Nhánh `"1"` — Xem các bưu cục:** Duyệt `offices` đánh số từ `1`, in `<k>. <tên>: <số lượng> bưu phẩm`.
   - **Nhánh `"2"` — Nhận bưu phẩm:**
     1. Đọc lần lượt `office_text`, `code`, `time_text`.
     2. Gọi `add_parcel(offices, office_text, code, time_text)` kiểm tra theo đúng 4 bước:
        - Kiểm tra `office_text` là số nguyên trong `1..len(offices)`.
        - Chuẩn hóa `code` (bỏ khoảng trắng, viết hoa), kiểm tra dạng `VP` + 4 chữ số, rồi kiểm tra không trùng với bất kỳ mã nào ở mọi bưu cục.
        - Gọi `check_time(time_text)` kiểm tra định dạng `HH:MM` trong `06:00..21:00`.
        - Nếu bưu cục đích có bưu phẩm, kiểm tra `giờ mới >= giờ bưu phẩm cuối`.
        - Nếu hợp lệ: thêm `(giờ, mã)` vào cuối bưu cục và trả về `(mã, tên_bưu_cục)`.
     3. In `Đã nhận <mã> tại bưu cục <tên>`; nếu bắt `ValueError` → in `Lỗi: <thông báo>`.
   - **Nhánh `"3"` — Xem bảng kê chung:**
     1. Gọi `rows, comparisons = merge_all(offices)` để trộn lần lượt từng bưu cục vào kết quả (không sửa `offices`).
     2. Gọi `show_rows(rows)` và in `Tổng <n> bưu phẩm, <c> phép so sánh`.
   - **Nhánh `"4"` — Xem bưu phẩm trong khung giờ:**
     1. Đọc `start_text`, `end_text`.
     2. Gọi `in_window(offices, start_text, end_text)`: kiểm tra hai mốc giờ bằng `check_time`, kiểm tra `start <= end`, gọi `merge_all(offices)` rồi lọc các phần tử có `start <= giờ <= end`.
     3. Nếu kết quả rỗng → in `Không có bưu phẩm trong khung giờ này`, ngược lại gọi `show_rows(rows)`; nếu bắt `ValueError` → in `Lỗi: <thông báo>`.
   - **Nhánh `"5"` — Thoát:** In `Tạm biệt!` và `break` kết thúc chương trình.
   - **Nhánh khác:** In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi lặp tiếp.

## 3. Trộn lần lượt: giải thuật, lưu đồ, chạy tay

**Giải thuật `merge_two(left, right)` và `merge_all(offices)`:**
1. Khởi tạo `merged = []`, `total_comparisons = 0`.
2. Duyệt từng bưu cục `parcels` trong `offices` theo thứ tự từ đầu đến cuối:
   - Gọi `merge_two(merged, parcels)`: đặt `i = 0`, `j = 0`, `count = 0`, `out = []`.
   - Khi `i < len(left)` và `j < len(right)`: tăng `count` thêm `1`; nếu `left[i][0] <= right[j][0]` thì thêm `left[i]` vào `out` và tăng `i`, ngược lại thêm `right[j]` và tăng `j`.
   - Nối phần còn lại của `left[i:]` hoặc `right[j:]` vào `out` (không phát sinh thêm phép so sánh).
   - Cập nhật `merged = out`, `total_comparisons += count`.
3. Trả về `(merged, total_comparisons)` (luôn là list mới, không sửa `offices`).

**Lưu đồ `merge_all`:**
```text
Bắt đầu -> Đặt merged = [], total = 0
-> Còn bưu cục tiếp theo (parcels) trong offices?
   - Không -> Trả về (merged, total) -> Kết thúc
   - Có -> Gọi merge_two(merged, parcels):
       + Đặt out = [], i = 0, j = 0, count = 0
       + Lặp khi i < len(left) và j < len(right):
           * count = count + 1
           * Nếu left[i][0] <= right[j][0]: thêm left[i] vào out, i = i + 1
           * Ngược lại: thêm right[j] vào out, j = j + 1
       + Nối phần còn lại của left hoặc right vào out
       + Gán merged = out, total = total + count
   -> Quay lại kiểm tra bưu cục tiếp theo
```

**Chạy tay trên 3 bưu cục mẫu:**
- Cầu Giấy: `[07:10 VP1001, 08:40 VP1004, 10:05 VP1007]`
- Hà Đông: `[07:10 VP1002, 09:00 VP1005]`
- Long Biên: `[06:55 VP1003, 08:40 VP1006, 11:30 VP1008]`

| Bước | Bưu cục trộn vào | Phép so sánh ở bước | Tổng so sánh | Kết quả `merged` sau bước |
| --- | --- | --- | --- | --- |
| 1 | Cầu Giấy (trộn với `[]`) | `0` (vòng lặp không chạy, chép thẳng 3 phần tử) | **0** | `VP1001(07:10), VP1004(08:40), VP1007(10:05)` |
| 2 | Hà Đông | `4`: `07:10<=07:10`(T), `08:40<=07:10`(F), `08:40<=09:00`(T), `10:05<=09:00`(F) | **4** | `VP1001(07:10), VP1002(07:10), VP1004(08:40), VP1005(09:00), VP1007(10:05)` |
| 3 | Long Biên | `7`: `07:10<=06:55`(F), `07:10<=08:40`(T), `07:10<=08:40`(T), `08:40<=08:40`(T), `09:00<=08:40`(F), `09:00<=11:30`(T), `10:05<=11:30`(T) | **11** | `VP1003(06:55), VP1001(07:10), VP1002(07:10), VP1004(08:40), VP1006(08:40), VP1005(09:00), VP1007(10:05), VP1008(11:30)` |

## 4. Quy định cùng giờ

- Trong `merge_all`, ta trộn theo đúng thứ tự từ bưu cục `1` đến `k`: mọi bưu phẩm thuộc các bưu cục đứng trước luôn nằm trong `left`, còn bưu cục đứng sau nằm trong `right`.
- Trong `merge_two`, điều kiện `left[i][0] <= right[j][0]` dùng dấu **`<=`** nên khi hai bưu phẩm cùng giờ (`==`), phép trộn luôn ưu tiên lấy phần tử ở `left` (bưu cục đứng trước) đưa vào kết quả trước.
- Kết hợp hai yếu tố này giúp phép trộn **ổn định**: mọi cặp bưu phẩm cùng giờ luôn giữ nguyên thứ tự bưu cục (như `VP1001` Cầu Giấy trước `VP1002` Hà Đông lúc `07:10`, `VP1004` Cầu Giấy trước `VP1006` Long Biên lúc `08:40`).

## 5. Chi phí khi có k bưu cục

- **Số phần tử được chép khi trộn lần lượt (`k` bưu cục, mỗi bưu cục `m` bưu phẩm):**
  - Lần `1` chép `m`, lần `2` chép `2m`, ..., lần `k` chép `km`.
  - Tổng số phần tử được chép là `m + 2m + ... + km = k(k + 1)m / 2 ≈ k²·m / 2` (tăng bậc hai theo `k`, tức `O(k²·m)`). Các bưu phẩm của bưu cục đầu bị chép đi chép lại tới `k` lần.
- **Gợi ý cách trộn khác tốn ít hơn (trộn theo cặp / chia đôi kiểu cây nhị phân):**
  - Thay vì dồn từng bưu cục vào một danh sách ngày càng dài, ta ghép từng cặp bưu cục kề nhau để trộn thành `k/2` danh sách cỡ `2m`, rồi lại ghép cặp trộn tiếp thành `k/4` danh sách cỡ `4m`, lặp lại khoảng `log₂ k` tầng cho đến khi còn 1 bảng kê chung.
  - Ở mỗi tầng chỉ chép tổng cộng `k·m` phần tử nên tổng chi phí giảm từ `O(k²·m)` xuống còn **`O(k·m·log k)`**, mà vẫn giữ đúng quy định cùng giờ nếu luôn đặt danh sách bên trái làm `left` và dùng `<=`.
