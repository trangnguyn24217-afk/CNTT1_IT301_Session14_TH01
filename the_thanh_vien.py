def make_members():
    return {
        "0912345678": 120,
        "0987654321": 250,
        "0901234567": 80,
        "0934567890": 500,
    }


def normalize_phone(phone):
    return str(phone).replace(" ", "").replace(".", "")


def validate_phone(phone):
    normalized = normalize_phone(phone)
    if len(normalized) != 10 or not normalized.isdigit() or not normalized.startswith("0"):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")
    return normalized


def _parse_integer(value):
    if isinstance(value, bool):
        raise ValueError
    if isinstance(value, int):
        return value
    if not isinstance(value, str):
        raise ValueError
    value = value.strip()
    # int() chấp nhận chuỗi số nguyên, nhưng không chấp nhận '1000.0'.
    if not value:
        raise ValueError
    return int(value)


def lookup_points(members, phone):
    normalized = validate_phone(phone)
    if normalized not in members:
        raise ValueError(f"Không có thành viên {normalized}")
    return members[normalized]


def register_member(members, phone):
    normalized = validate_phone(phone)
    if normalized in members:
        raise ValueError("Số điện thoại đã là thành viên")
    members[normalized] = 0
    return members[normalized]


def earn_points(members, phone, amount):
    normalized = validate_phone(phone)
    if normalized not in members:
        raise ValueError(f"Không có thành viên {normalized}")

    try:
        invoice_amount = _parse_integer(amount)
    except (ValueError, TypeError):
        raise ValueError("Số tiền phải là số nguyên từ 1000 trở lên")

    if invoice_amount < 1000:
        raise ValueError("Số tiền phải là số nguyên từ 1000 trở lên")

    earned = invoice_amount // 1000
    members[normalized] += earned
    return members[normalized]


def redeem_points(members, phone, points):
    """Đổi điểm; chỉ cập nhật khi số điểm hợp lệ và đủ số dư."""
    normalized = validate_phone(phone)
    if normalized not in members:
        raise ValueError(f"Không có thành viên {normalized}")

    try:
        redeem_amount = _parse_integer(points)
    except (ValueError, TypeError):
        raise ValueError("Số điểm đổi phải là số nguyên dương")

    if redeem_amount <= 0:
        raise ValueError("Số điểm đổi phải là số nguyên dương")

    current_points = members[normalized]
    if redeem_amount > current_points:
        raise ValueError(f"Không đủ điểm (hiện có {current_points})")

    members[normalized] -= redeem_amount
    return members[normalized]


def cancel_member(members, phone):
    normalized = validate_phone(phone)
    if normalized not in members:
        raise ValueError(f"Không có thành viên {normalized}")
    del members[normalized]
    return normalized
