# Phân tích và thiết kế: bảng giá Bách Hóa Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem bảng giá** (`sort_by_price`) | Không có dữ liệu nhập thêm (dùng list `items` hiện có, mỗi phần tử là `[tên, giá]`) | In từng dòng theo mẫu `1. Hành lá - 8000 đ/kg` đến món đắt nhất (xếp giá tăng dần; nếu `items` rỗng thì in `Bảng giá hiện đang trống.`) | - **Bẫy 3 (cùng giá)**: 3 món cùng `20000` như `["Xà lách", 20000]`, `["Bầu", 20000]`, `["Mướp", 20000]` luôn ra thứ tự `Bầu`, `Mướp`, `Xà lách` ở mọi lần xem<br>- **Bẫy 4 (không sửa bảng gốc)**: chép từng cặp `[tên, giá]` nên `items` giữ nguyên thứ tự nhập hàng<br>- **Bẫy 5 (cửa hàng lớn)**: tự viết Selection sort, không dùng `sort()`/`sorted()`, 2.000 mặt hàng chạy xong trong khoảng `0,55` giây |
| **2. Thêm mặt hàng** (`add_item`) | `name` (`str`): tên mặt hàng; `price_text` (`str`): giá (đồng/kg) | Thêm `[clean_name, price]` vào cuối `items`, in `Đã thêm <tên đã bỏ khoảng trắng>` (ví dụ `Đã thêm Bí đỏ`) | - **Tên rỗng / toàn khoảng trắng**: `Lỗi: Tên mặt hàng không được để trống`<br>- **Bẫy 1 (tên khác kiểu hoa thường/khoảng trắng)**: `"hành lá"` trùng `"Hành lá"`, `"CÀ CHUA"` trùng `"Cà chua"` -> `Lỗi: Mặt hàng đã có: <tên đã bỏ khoảng trắng>` (ví dụ `Lỗi: Mặt hàng đã có: hành lá`)<br>- **Bẫy 2 (giá sai)**: `"999"`, `"500001"`, `"12.5"`, `"-2000"`, `"abc"`, `""` -> `Lỗi: Giá phải là số nguyên từ 1000 đến 500000` (không thêm vào bảng) |
| **3. Đổi giá** (`update_price`) | `name` (`str`): tên mặt hàng cần đổi; `price_text` (`str`): giá mới (đồng/kg) | Cập nhật giá mới trong `items`, in `Đã đổi giá <tên gốc>: <giá cũ> -> <giá mới>` (ví dụ `Đã đổi giá Cà chua: 25000 -> 7000`) | - **Bẫy 1 (tên khác kiểu)**: gõ `"cà chua"` vẫn tìm đúng `"Cà chua"` và trả tên chuẩn `"Cà chua"`<br>- **Tên rỗng**: `Lỗi: Tên mặt hàng không được để trống`<br>- **Không tồn tại**: `Lỗi: Không có mặt hàng <tên đã bỏ khoảng trắng>` (ví dụ `Lỗi: Không có mặt hàng Bắp cải`)<br>- **Bẫy 2 (giá mới sai)**: `Lỗi: Giá phải là số nguyên từ 1000 đến 500000` (giá cũ giữ nguyên) |
| **4. Xem k món rẻ nhất** (`cheapest`) | `k_text` (`str`): số lượng mặt hàng muốn xem (`1` đến `n = len(items)`) | In `k` dòng rẻ nhất theo thứ tự tăng dần giá (cùng giá theo tên), cùng định dạng `1. <tên> - <giá> đ/kg` | - **`k` sai dạng hoặc ngoài khoảng `1..n`** (`"0"`, `"6"` khi có 5 món, `"7"` khi có 6 món, `"-1"`, `"x"`, `""`): `Lỗi: Số mặt hàng phải từ 1 đến <n>`<br>- **Bẫy 3 & Bẫy 4**: dùng kết quả của `sort_by_price(items)[:k]` nên vẫn giữ thứ tự tên khi cùng giá và không làm thay đổi bảng gốc |
| **5. Thoát** | `choice == "5"` (`str`) | In `Đang có <số mặt hàng> mặt hàng. Tạm biệt!` rồi kết thúc vòng lặp | Nhập lựa chọn ngoài `1–5` (ví dụ `"9"`): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và quay lại menu |

*(Mọi hàm nghiệp vụ trong `bang_gia.py` không gọi `input()` hay `print()`, chỉ ném `ValueError` với thông báo đúng từng chữ; `main.py` bắt `ValueError` và in `"Lỗi: <thông báo>"` để chương trình không dừng đột ngột khi gặp dữ liệu sai.)*

## 2. Luồng chương trình

### 2.1. Vòng lặp menu trong `main.py`

```text
items ← make_items()            # Nạp 5 mặt hàng mẫu theo thứ tự nhập hàng
Lặp vô hạn:
    In menu chính (show_menu)
    choice ← input("Chọn chức năng (1-5): ").strip()

    Nếu choice == "1":          # Xem bảng giá tăng dần
        Nếu items rỗng:
            In "Bảng giá hiện đang trống."
        Ngược lại:
            show_rows(sort_by_price(items))

    Ngược lại nếu choice == "2": # Thêm mặt hàng
        Đọc name_text, price_text
        Thử: added_name ← add_item(items, name_text, price_text)
             In "Đã thêm {added_name}"
        Bắt ValueError as error:
             In "Lỗi: {error}"

    Ngược lại nếu choice == "3": # Đổi giá
        Đọc name_text, price_text
        Thử: item_name, old_price, new_price ← update_price(items, name_text, price_text)
             In "Đã đổi giá {item_name}: {old_price} -> {new_price}"
        Bắt ValueError as error:
             In "Lỗi: {error}"

    Ngược lại nếu choice == "4": # Xem k món rẻ nhất
        Đọc k_text
        Thử: rows ← cheapest(items, k_text)
             show_rows(rows)
        Bắt ValueError as error:
             In "Lỗi: {error}"

    Ngược lại nếu choice == "5": # Thoát
        In "Đang có {len(items)} mặt hàng. Tạm biệt!"
        Thoát vòng lặp

    Ngược lại:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

### 2.2. Các hàm nghiệp vụ trong `bang_gia.py`

1. **`make_items()`** *(có sẵn)*: trả về 5 cặp `[tên, giá]` ban đầu theo thứ tự hàng về.
2. **`check_price(text)`**: bỏ khoảng trắng hai đầu (`strip()`), kiểm tra toàn bộ là chữ số ASCII (`isascii() and isdigit()`), ép sang `int` và kiểm tra `1000 <= price <= 500000`. Sai thì ném `ValueError("Giá phải là số nguyên từ 1000 đến 500000")`.
3. **`find_index(items, name)`**: chuẩn hóa tên cần tìm bằng `name.strip().lower()`, duyệt `items` so với `pair[0].strip().lower()`; trả về chỉ số đầu tiên khớp hoặc `-1` nếu không có.
4. **`add_item(items, name, price_text)`**: cắt khoảng trắng `name` -> `clean_name`; nếu rỗng thì báo lỗi tên trống; nếu `find_index(items, clean_name) != -1` thì báo `Mặt hàng đã có: <clean_name>`; gọi `check_price(price_text)` (kiểm tra trước khi thêm để lỗi giá không làm bẩn list); cuối cùng `items.append([clean_name, price])` và trả `clean_name`.
5. **`update_price(items, name, price_text)`**: cắt khoảng trắng `name`; rỗng thì báo lỗi tên trống; tìm vị trí qua `find_index`, không có thì báo `Không có mặt hàng <clean_name>`; gọi `check_price(price_text)` trước khi ghi đè giá cũ; trả về bộ `(item_name, old_price, new_price)` với `item_name` là tên gốc đang lưu trong bảng.
6. **`sort_by_price(items)`**: chép từng cặp `[tên, giá]`, chạy Selection sort tăng dần theo giá (bằng giá thì theo tên), trả về list mới mà không sửa `items`.
7. **`cheapest(items, k_text)`**: cắt khoảng trắng `k_text`, kiểm tra số nguyên ASCII nằm trong `[1, len(items)]` (sai thì báo `Số mặt hàng phải từ 1 đến <n>`), rồi trả về `sort_by_price(items)[:k]`.

## 3. Selection sort trên bản chép: giải thuật, lưu đồ, chạy tay

### 3.1. Giải thuật từng bước

- **B1:** Tạo bản chép độc lập từng cặp `[tên, giá]`: `copied_items = [pair[:] for pair in items]`, đặt `count = len(copied_items)`.
- **B2:** Cho chỉ số lượt `i` chạy từ `0` đến `count - 2` (nếu `count <= 1`, bỏ qua vòng lặp và sang B6).
- **B3:** Khởi tạo `min_index = i`, lưu tạm `min_name = copied_items[i][0]`, `min_price = copied_items[i][1]`.
- **B4:** Cho chỉ số `j` chạy từ `i + 1` đến `count - 1`: lấy `cur_name`, `cur_price` của `copied_items[j]`. Nếu `cur_price < min_price`, hoặc `cur_price == min_price` và `cur_name < min_name`, thì cập nhật `min_index = j`, `min_name = cur_name`, `min_price = cur_price`.
- **B5:** Sau khi duyệt hết `j`, nếu `min_index != i` thì hoán đổi `copied_items[i]` và `copied_items[min_index]`. Quay lại B2 tăng `i`.
- **B6:** Trả về `copied_items` (list gốc `items` vẫn giữ nguyên thứ tự và giá cũ).

### 3.2. Lưu đồ

```mermaid
flowchart TD
    S(["Bắt đầu: nhận items"]) --> B1["B1: Chép từng cặp<br/>copied_items = [pair[:] for pair in items]<br/>count = len(copied_items), i = 0"]
    B1 --> C1{"i nhỏ hơn count - 1?"}
    C1 -- "Sai" --> E(["B6: Trả về copied_items"])
    C1 -- "Đúng" --> B3["B3: min_index = i<br/>lưu min_name, min_price; j = i + 1"]
    B3 --> C2{"j nhỏ hơn count?"}
    C2 -- "Đúng" --> C3{"cur_price nhỏ hơn min_price<br/>hoặc bằng giá và cur_name nhỏ hơn min_name?"}
    C3 -- "Đúng" --> U["Cập nhật min_index = j,<br/>min_name, min_price"]
    C3 -- "Sai" --> INCJ["j = j + 1"]
    U --> INCJ
    INCJ --> C2
    C2 -- "Sai" --> C4{"min_index khác i?"}
    C4 -- "Đúng" --> SW["B5: Hoán đổi copied_items[i]<br/>và copied_items[min_index]"]
    C4 -- "Sai" --> INCI["i = i + 1"]
    SW --> INCI
    INCI --> C1
```

### 3.3. Chạy tay trên 5 mặt hàng mẫu

Dữ liệu ban đầu (`count = 5`):
`[["Cải ngọt", 18000], ["Cà chua", 25000], ["Hành lá", 8000], ["Khoai tây", 32000], ["Cà rốt", 22000]]`

| Lượt | Phần tử nhỏ nhất tìm được (`min_index`) | Hoán đổi | List `copied_items` sau lượt |
|---|---|---|---|
| `i = 0` (4 lần so: `j = 1..4`) | `min_index = 2` (`["Hành lá", 8000]`) | `copied_items[0]` (`Cải ngọt`) ↔ `copied_items[2]` (`Hành lá`) | `[["Hành lá", 8000], ["Cà chua", 25000], ["Cải ngọt", 18000], ["Khoai tây", 32000], ["Cà rốt", 22000]]` |
| `i = 1` (3 lần so: `j = 2..4`) | `min_index = 2` (`["Cải ngọt", 18000]`) | `copied_items[1]` (`Cà chua`) ↔ `copied_items[2]` (`Cải ngọt`) | `[["Hành lá", 8000], ["Cải ngọt", 18000], ["Cà chua", 25000], ["Khoai tây", 32000], ["Cà rốt", 22000]]` |
| `i = 2` (2 lần so: `j = 3..4`) | `min_index = 4` (`["Cà rốt", 22000]`) | `copied_items[2]` (`Cà chua`) ↔ `copied_items[4]` (`Cà rốt`) | `[["Hành lá", 8000], ["Cải ngọt", 18000], ["Cà rốt", 22000], ["Khoai tây", 32000], ["Cà chua", 25000]]` |
| `i = 3` (1 lần so: `j = 4`) | `min_index = 4` (`["Cà chua", 25000]`) | `copied_items[3]` (`Khoai tây`) ↔ `copied_items[4]` (`Cà chua`) | `[["Hành lá", 8000], ["Cải ngọt", 18000], ["Cà rốt", 22000], ["Cà chua", 25000], ["Khoai tây", 32000]]` |

Sau 4 lượt (`i = 0..3`), mảng bản chép đã tăng dần hoàn toàn theo giá: `Hành lá (8000)` → `Cải ngọt (18000)` → `Cà rốt (22000)` → `Cà chua (25000)` → `Khoai tây (32000)`, còn `items` gốc vẫn giữ nguyên thứ tự nhập hàng ban đầu.

## 4. Số phép so sánh

Ở mỗi lượt `i` (`0, 1, ..., n - 2`), vòng lặp trong `for j in range(i + 1, n)` luôn chạy đúng `n - 1 - i` lần. Tổng số phép so sánh giữa hai mặt hàng với `n` phần tử là:

$$
(n - 1) + (n - 2) + \dots + 1 = rac{n(n - 1)}{2}
$$

Độ phức tạp thời gian là **`O(n²)`** trong mọi trường hợp (tốt nhất, trung bình và xấu nhất):

- Với **`n = 5`** mặt hàng mẫu: `4 + 3 + 2 + 1 = 10` phép so sánh.
- Với **`n = 2.000`** mặt hàng: `2.000 × 1.999 / 2 = 1.999.000` phép so sánh. Trên Python khi chạy thử `sort_by_price` với 2.000 mặt hàng (Bẫy 5), thời gian thực tế là **`0,5506` giây** (đạt yêu cầu dưới `3` giây; do so sánh trực tiếp `cur_price` và `cur_name` thay vì tạo `tuple` mới ở mỗi vòng lặp nên giảm đáng kể chi phí bộ nhớ tạm).

**Vì sao Selection sort tốn như nhau dù bảng đã gần xếp xong?**
Vì thuật toán **không có cơ chế kiểm tra sớm hay cờ dừng sớm**. Tại mỗi vị trí `i`, dù đoạn phía sau `copied_items[i..n-1]` đã đúng thứ tự tăng dần rồi, chương trình vẫn phải duyệt qua toàn bộ `j = i + 1` đến `n - 1` mới đủ cơ sở khẳng định `copied_items[i]` đúng là phần tử nhỏ nhất. Do đó, dữ liệu đã xếp, gần xếp xong hay xáo trộn đều tốn y hệt `n(n - 1) / 2` phép so sánh.

## 5. Chép từng cặp

Cấu trúc `items` là một **list lồng nhau**: list bên ngoài chứa các tham chiếu trỏ tới từng list con `[tên, giá]` (kiểu *mutable* — có thể thay đổi nội dung trực tiếp).

- **Nếu chỉ chép nông lớp ngoài (`shallow_board = items[:]`):** ta chỉ tạo ra một list ngoài mới. Việc hoán đổi vị trí trong quá trình sắp xếp không làm đảo thứ tự của `items`, **nhưng** mỗi phần tử `shallow_board[k]` vẫn trỏ chung về cùng một list con `[tên, giá]` với `items`. Khi người dùng gọi chức năng 3 đổi giá (ví dụ `update_price(items, "cà chua", "7000")`), lệnh `items[index][1] = 7000` sẽ sửa thẳng vào list con dùng chung đó, khiến bảng giá cũ `shallow_board` đã lấy trước đó bị biến thành `["Cà chua", 7000]` luôn.
- **Nếu chép từng cặp (`copied_items = [pair[:] for pair in items]`):** mỗi cặp `[tên, giá]` đều được tạo thành một list con mới tách biệt hoàn toàn trong bộ nhớ. Sau khi chạy thử trên Python với kịch bản đổi giá Cà chua từ `25000` xuống `7000`:
  - `items` gốc: `["Cà chua", 7000]` (đã cập nhật).
  - Bảng chép nông (`items[:]`): `["Cà chua", 7000]` (**bị đổi lây theo bảng gốc**).
  - Bảng chép từng cặp (`sort_by_price(items)`): `["Cà chua", 25000]` (**giữ nguyên độc lập như thời điểm xuất bảng**).

Nhờ đó, bảng giá đã trả về (hoặc dữ liệu khuyến mãi đã chốt ở chức năng 4) không bị thay đổi ngoài ý muốn mỗi khi nhân viên cập nhật giá mới trong ngày.
