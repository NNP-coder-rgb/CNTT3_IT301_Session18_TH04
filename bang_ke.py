"""Bảng kê bưu phẩm trong ngày của Viettel Post: trộn danh sách đã xếp của nhiều bưu cục thành một bảng kê."""


def make_offices():
    """Có sẵn. Dữ liệu mẫu: list các cặp (tên bưu cục, list (giờ nhận, mã bưu phẩm) đã xếp theo giờ)."""
    return [("Cầu Giấy", [("07:10", "VP1001"), ("08:40", "VP1004"), ("10:05", "VP1007")]),
            ("Hà Đông", [("07:10", "VP1002"), ("09:00", "VP1005")]),
            ("Long Biên", [("06:55", "VP1003"), ("08:40", "VP1006"), ("11:30", "VP1008")])]


def check_time(text):
    """Có sẵn. Giờ dạng HH:MM từ 06:00 đến 21:00; sai thì ValueError."""
    t = text.strip()
    if not (len(t) == 5 and t[2] == ":" and t[:2].isdigit() and t[3:].isdigit()) or int(t[3:]) > 59 \
            or not "06:00" <= t <= "21:00":
        raise ValueError("Giờ phải có dạng HH:MM từ 06:00 đến 21:00")
    return t


def add_parcel(offices, office_text, code, time_text):
    """Thêm bưu phẩm vào cuối bưu cục thứ office_text (đếm từ 1); trả (mã, tên bưu cục).

    Kiểm tra theo thứ tự: số bưu cục, mã (VP và 4 chữ số, không trùng ở mọi bưu cục), giờ, giờ không sớm hơn bưu phẩm cuối.
    """
    # 1. Kiểm tra số thứ tự bưu cục
    office_count = len(offices)
    try:
        office_number = int(office_text.strip())
    except ValueError:
        raise ValueError(f"Bưu cục phải từ 1 đến {office_count}")

    if office_number < 1 or office_number > office_count:
        raise ValueError(f"Bưu cục phải từ 1 đến {office_count}")

    # 2. Kiểm tra định dạng mã (VP + 4 chữ số) và trùng mã ở mọi bưu cục
    normalized_code = code.strip().upper()
    if len(normalized_code) != 6 or normalized_code[:2] != "VP" or not normalized_code[2:].isdigit():
        raise ValueError("Mã bưu phẩm phải có dạng VP và 4 chữ số")

    for _, parcels in offices:
        for _, existing_code in parcels:
            if existing_code.upper() == normalized_code:
                raise ValueError(f"Mã bưu phẩm đã có: {normalized_code}")

    # 3. Kiểm tra định dạng và khoảng giờ nhận
    valid_time = check_time(time_text)

    # 4. Kiểm tra giờ nhận không sớm hơn bưu phẩm cuối cùng của bưu cục
    office_name, target_parcels = offices[office_number - 1]
    if len(target_parcels) > 0:
        last_time = target_parcels[-1][0]
        if valid_time < last_time:
            raise ValueError(f"Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục ({last_time})")

    target_parcels.append((valid_time, normalized_code))
    return normalized_code, office_name


def merge_two(left, right):
    """Trộn hai list đã xếp theo giờ thành list MỚI; cùng giờ lấy left trước; trả (list, số phép so sánh)."""
    merged = []
    i = 0
    j = 0
    comparisons = 0
    left_len = len(left)
    right_len = len(right)

    # So sánh từng phần tử ở đầu hai danh sách; dùng <= để cùng giờ luôn lấy bên left trước
    while i < left_len and j < right_len:
        comparisons = comparisons + 1
        if left[i][0] <= right[j][0]:
            merged.append(left[i])
            i = i + 1
        else:
            merged.append(right[j])
            j = j + 1

    # Nối phần còn lại của danh sách chưa duyệt hết
    if i < left_len:
        merged.extend(left[i:])
    if j < right_len:
        merged.extend(right[j:])

    return merged, comparisons


def merge_all(offices):
    """Bảng kê chung: trộn lần lượt từng bưu cục vào kết quả (bắt đầu từ list rỗng); trả (list MỚI, tổng số phép so sánh).

    Cùng giờ thì bưu phẩm của bưu cục đứng trước trong danh sách đi trước. Không sửa dữ liệu bưu cục.
    """
    merged = []
    total_comparisons = 0
    for _, parcels in offices:
        merged, step_comparisons = merge_two(merged, parcels)
        total_comparisons = total_comparisons + step_comparisons
    return merged, total_comparisons


def in_window(offices, start_text, end_text):
    """Các bưu phẩm của bảng kê chung có giờ nhận từ start đến end (tính cả hai đầu)."""
    start_time = check_time(start_text)
    end_time = check_time(end_text)
    if start_time > end_time:
        raise ValueError("Giờ bắt đầu không được muộn hơn giờ kết thúc")

    all_parcels, _ = merge_all(offices)
    filtered = []
    for parcel in all_parcels:
        if start_time <= parcel[0] <= end_time:
            filtered.append(parcel)
    return filtered
