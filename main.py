"""Giao diện dòng lệnh WinMart Member Points CLI."""

from the_thanh_vien import (
    make_members,
    lookup_points,
    register_member,
    earn_points,
    redeem_points,
    cancel_member,
    validate_phone,
)


MENU = """===== WINMART - THẺ THÀNH VIÊN =====
1. Tra điểm
2. Đăng ký thành viên
3. Tích điểm theo hóa đơn
4. Đổi điểm
5. Hủy thẻ
6. Thoát"""


def print_menu():
    print(MENU)


def run():
    # Khởi tạo dict một lần khi chương trình bắt đầu.
    members = make_members()

    while True:
        print_menu()
        try:
            choice = input("Chọn chức năng (1-6): ").strip()
        except EOFError:
            # Cho phép kết thúc an toàn khi luồng nhập đã đóng.
            print(f"Tổng số thành viên: {len(members)}")
            break

        try:
            if choice == "1":
                phone = input("Số điện thoại: ")
                points = lookup_points(members, phone)
                # In số đã chuẩn hóa để các cách nhập khác nhau cùng một định danh.
                normalized = validate_phone(phone)
                print(f"Thành viên {normalized}: {points} điểm")

            elif choice == "2":
                phone = input("Số điện thoại: ")
                normalized = validate_phone(phone)
                register_member(members, phone)
                print(f"Đã đăng ký {normalized}, điểm: 0")

            elif choice == "3":
                phone = input("Số điện thoại: ")
                amount = input("Số tiền hóa đơn: ")
                normalized = validate_phone(phone)
                new_points = earn_points(members, phone, amount)
                print(f"Đã tích điểm cho {normalized}. Số điểm hiện tại: {new_points}")

            elif choice == "4":
                phone = input("Số điện thoại: ")
                points = input("Số điểm muốn đổi: ")
                normalized = validate_phone(phone)
                remaining = redeem_points(members, phone, points)
                print(f"Đổi điểm thành công cho {normalized}. Còn lại: {remaining} điểm")

            elif choice == "5":
                phone = input("Số điện thoại: ")
                normalized = cancel_member(members, phone)
                print(f"Đã hủy thẻ thành viên {normalized}")

            elif choice == "6":
                print(f"Tổng số thành viên: {len(members)}")
                break

            else:
                print("Lỗi: Vui lòng chọn chức năng từ 1 đến 6")

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    run()
