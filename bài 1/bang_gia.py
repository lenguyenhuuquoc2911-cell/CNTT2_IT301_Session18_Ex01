"""Bảng giá rau củ trong ngày của Bách Hóa Xanh: xem tăng dần theo giá, thêm, đổi giá, món rẻ nhất."""


def make_items():
    """Có sẵn. Dữ liệu mẫu: list các cặp [tên mặt hàng, giá (đồng/kg)] theo thứ tự nhập."""
    return [["Cải ngọt", 18000], ["Cà chua", 25000], ["Hành lá", 8000], ["Khoai tây", 32000], ["Cà rốt", 22000]]


def check_price(text):
    """Giá là số nguyên từ 1000 đến 500000; sai thì ValueError."""
    price_str = text.strip()
    if not (price_str.isascii() and price_str.isdigit()):
        raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")
    price = int(price_str)
    if price < 1000 or price > 500000:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")
    return price


def find_index(items, name):
    """Vị trí mặt hàng có tên name (không phân biệt hoa thường, bỏ khoảng trắng hai đầu); không có thì -1."""
    target_name = name.strip().lower()
    for index, pair in enumerate(items):
        if pair[0].strip().lower() == target_name:
            return index
    return -1


def add_item(items, name, price_text):
    """Thêm mặt hàng mới vào cuối; trả tên đã bỏ khoảng trắng."""
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Tên mặt hàng không được để trống")
    if find_index(items, clean_name) != -1:
        raise ValueError(f"Mặt hàng đã có: {clean_name}")
    price = check_price(price_text)
    items.append([clean_name, price])
    return clean_name


def update_price(items, name, price_text):
    """Đổi giá mặt hàng đã có; trả (tên, giá cũ, giá mới)."""
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Tên mặt hàng không được để trống")
    index = find_index(items, clean_name)
    if index == -1:
        raise ValueError(f"Không có mặt hàng {clean_name}")
    # Kiểm tra giá hợp lệ trước khi cập nhật để lỗi không làm đổi bảng
    new_price = check_price(price_text)
    item_name = items[index][0]
    old_price = items[index][1]
    items[index][1] = new_price
    return (item_name, old_price, new_price)


def sort_by_price(items):
    """List MỚI các cặp xếp giá tăng dần, cùng giá thì theo tên; Selection sort, không sửa items."""
    # Chép từng cặp [tên, giá] để đổi giá ở bảng gốc về sau không ảnh hưởng bản đã xuất
    copied_items = [pair[:] for pair in items]
    count = len(copied_items)
    for i in range(count - 1):
        min_index = i
        min_name = copied_items[i][0]
        min_price = copied_items[i][1]
        for j in range(i + 1, count):
            cur_name = copied_items[j][0]
            cur_price = copied_items[j][1]
            # Ưu tiên giá tăng dần; cùng giá thì xếp theo tên tăng dần
            if cur_price < min_price or (cur_price == min_price and cur_name < min_name):
                min_index = j
                min_name = cur_name
                min_price = cur_price
        if min_index != i:
            copied_items[i], copied_items[min_index] = copied_items[min_index], copied_items[i]
    return copied_items


def cheapest(items, k_text):
    """k mặt hàng rẻ nhất (k từ 1 đến số mặt hàng), theo thứ tự tăng dần."""
    total_items = len(items)
    k_str = k_text.strip()
    if not (k_str.isascii() and k_str.isdigit()):
        raise ValueError(f"Số mặt hàng phải từ 1 đến {total_items}")
    k = int(k_str)
    if k < 1 or k > total_items:
        raise ValueError(f"Số mặt hàng phải từ 1 đến {total_items}")
    return sort_by_price(items)[:k]
