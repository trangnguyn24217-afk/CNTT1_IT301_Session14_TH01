"""Thẻ thành viên WinMart: tra, đăng ký, tích điểm, đổi điểm, hủy thẻ theo số điện thoại."""


def normalize_phone(text):
    """Có sẵn. Bỏ khoảng trắng và dấu chấm trong số điện thoại."""
    return text.replace(" ", "").replace(".", "")


def make_members():
    """Có sẵn. Dữ liệu mẫu: số điện thoại -> điểm."""
    return {"0912345678": 120, "0987654321": 35, "0901112223": 0, "0933444555": 480}


def check_phone(phone):
    """Số đã chuẩn hóa: 10 chữ số, bắt đầu bằng 0; sai thì ValueError."""
    if len(phone) != 10 or not (phone.isascii() and phone.isdigit()) or phone[0] != "0":
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")
    return phone


def find_member(members, text):
    """Điểm của thành viên; không có thì ValueError("Không có thành viên <số>")."""
    phone = check_phone(normalize_phone(text))
    if phone not in members:
        raise ValueError("Không có thành viên " + phone)
    return members[phone]


def register(members, text):
    """Đăng ký thành viên mới với 0 điểm; trả số đã chuẩn hóa."""
    phone = check_phone(normalize_phone(text))
    if phone in members:
        raise ValueError("Số điện thoại đã là thành viên")
    members[phone] = 0
    return phone


def parse_whole_number(text):
    """Chuỗi chỉ gồm chữ số 0-9 (bỏ khoảng trắng hai đầu) thì trả số nguyên; không thì None."""
    text = text.strip()
    if text.isascii() and text.isdigit():
        return int(text)
    return None


def add_points(members, text, amount_text):
    """Tích điểm: mỗi 1.000 đồng hóa đơn được 1 điểm; trả (điểm cộng, tổng điểm)."""
    phone = normalize_phone(text)
    find_member(members, phone)
    amount = parse_whole_number(amount_text)
    if amount is None or amount < 1000:
        raise ValueError("Số tiền phải là số nguyên từ 1000 trở lên")
    points = amount // 1000
    members[phone] += points
    return points, members[phone]


def redeem(members, text, points_text):
    """Đổi điểm; trả số điểm còn lại."""
    phone = normalize_phone(text)
    current = find_member(members, phone)
    points = parse_whole_number(points_text)
    if points is None or points <= 0:
        raise ValueError("Số điểm đổi phải là số nguyên dương")
    if points > current:
        raise ValueError(f"Không đủ điểm (hiện có {current})")
    members[phone] = current - points
    return members[phone]


def cancel(members, text):
    """Hủy thẻ; trả số điểm bị hủy theo thẻ."""
    phone = normalize_phone(text)
    find_member(members, phone)
    return members.pop(phone)