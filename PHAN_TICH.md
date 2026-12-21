# PHÂN TÍCH — WinMart Member Points CLI

## 1. Mục tiêu

Quản lý điểm thành viên bằng `dict`, trong đó khóa là số điện thoại đã chuẩn hóa và giá trị là số điểm nguyên không âm.

```python
members = {
    "0912345678": 120,
    "0987654321": 250,
    "0901234567": 80,
    "0934567890": 500,
}
```

Không dùng list để duyệt tuần tự khi tra cứu. Mọi thao tác tra cứu, đăng ký, tích điểm, đổi điểm và hủy thẻ đều thao tác trực tiếp trên khóa dict.

## 2. Chuẩn hóa và kiểm tra số điện thoại

### Input
Một chuỗi số điện thoại do thu ngân nhập.

### Xử lý
1. Bỏ dấu cách và dấu chấm.
2. Kiểm tra chuỗi sau chuẩn hóa có đúng 10 ký tự.
3. Kiểm tra tất cả ký tự đều là chữ số.
4. Kiểm tra chữ số đầu tiên là `0`.

### Output
- Hợp lệ: trả về chuỗi chuẩn hóa, ví dụ `0912 345 678` → `0912345678`.
- Không hợp lệ: `ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")`.

Các trường hợp 9 chữ số, 11 chữ số, không bắt đầu bằng 0, có chữ cái hoặc chuỗi rỗng đều bị từ chối.

## 3. Input/Output từng chức năng

### Chức năng 1 — Tra điểm

- Input: số điện thoại.
- Thành công: trả về số điểm hiện có và CLI in `Thành viên <số_đã_chuẩn_hóa>: <điểm> điểm`.
- Sai định dạng: báo `Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`.
- Số hợp lệ nhưng chưa đăng ký: báo `Không có thành viên <số_đã_chuẩn_hóa>`.
- Không thay đổi dữ liệu.

### Chức năng 2 — Đăng ký

- Input: số điện thoại.
- Thành công: thêm khóa mới với giá trị `0`; in `Đã đăng ký <số_đã_chuẩn_hóa>, điểm: 0`.
- Sai định dạng: báo lỗi định dạng số điện thoại.
- Số đã tồn tại, kể cả nhập bằng cách viết khác: báo `Số điện thoại đã là thành viên`.
- Không ghi đè điểm của thành viên cũ.

### Chức năng 3 — Tích điểm

- Input: số điện thoại và số tiền hóa đơn.
- Số tiền phải là số nguyên từ 1.000 trở lên.
- Điểm cộng thêm: `số_tiền // 1000`.
- Thành công: cộng điểm vào số dư hiện tại.
- Số tiền dưới 1.000, âm, thập phân, chữ hoặc rỗng: báo `Số tiền phải là số nguyên từ 1000 trở lên`.
- Số điện thoại sai hoặc không tồn tại: báo lỗi tương ứng.
- Mọi lỗi đều không làm thay đổi điểm.

Ví dụ: hóa đơn `12500` đồng được cộng `12` điểm.

### Chức năng 4 — Đổi điểm

- Input: số điện thoại và số điểm muốn đổi.
- Số điểm đổi phải là số nguyên dương.
- Nếu số điểm đổi lớn hơn số dư: báo `Không đủ điểm (hiện có <điểm>)`.
- Nếu thành công: trừ đúng số điểm yêu cầu.
- Nhập `0`, số âm, số thập phân, chữ hoặc rỗng: báo `Số điểm đổi phải là số nguyên dương`.
- Số điện thoại sai hoặc không tồn tại: báo lỗi tương ứng.
- Không trừ điểm nếu bất kỳ điều kiện nào không hợp lệ.

### Chức năng 5 — Hủy thẻ

- Input: số điện thoại.
- Thành công: xóa khóa khỏi dict.
- Không tồn tại: báo `Không có thành viên <số_đã_chuẩn_hóa>`.
- Sai định dạng: báo lỗi định dạng số điện thoại.
- Sau khi hủy, tra điểm, tích điểm hoặc đổi điểm bằng số đó đều báo không có thành viên.

### Chức năng 6 — Thoát

- Input: lựa chọn `6`.
- Output: in tổng số thành viên hiện còn trong dict rồi kết thúc chương trình.

### Lựa chọn menu không hợp lệ

Nếu lựa chọn không thuộc `1` đến `6`, in thông báo lỗi và quay lại menu; chương trình không bị dừng.

## 4. Luồng chương trình

```text
Bắt đầu
   |
   v
Tạo dict members = make_members()
   |
   v
Hiển thị menu và nhận lựa chọn
   |
   +---- 1: Nhận phone -> chuẩn hóa/kiểm tra -> tra dict -> in điểm
   |
   +---- 2: Nhận phone -> chuẩn hóa/kiểm tra -> kiểm tra trùng -> thêm 0 điểm
   |
   +---- 3: Nhận phone, amount -> kiểm tra thành viên -> kiểm tra amount
   |                                  -> cộng amount // 1000
   |
   +---- 4: Nhận phone, points -> kiểm tra thành viên -> kiểm tra points
   |                                  -> kiểm tra số dư -> trừ điểm
   |
   +---- 5: Nhận phone -> kiểm tra thành viên -> xóa khóa
   |
   +---- 6: In số thành viên -> kết thúc
   |
   +---- Khác: In lỗi -> quay lại menu
                  |
                  v
             Menu tiếp theo
```

Các hàm nghiệp vụ chỉ nhận dữ liệu qua tham số và trả kết quả hoặc phát sinh `ValueError`. `main.py` chịu trách nhiệm nhập/xuất và bắt lỗi.

## 5. Vì sao phải chuẩn hóa trước khi tra dict?

Dict tra cứu theo khóa. Các chuỗi sau là ba khóa khác nhau đối với Python:

- `0912 345 678`
- `0912.345.678`
- `0912345678`

Nếu không chuẩn hóa, chương trình có thể coi cùng một số điện thoại là nhiều thành viên khác nhau. Hệ quả:
- Tra cứu có thể báo không tìm thấy dù thành viên đã tồn tại.
- Đăng ký trùng có thể lọt qua.
- Điểm có thể bị phân tán giữa nhiều khóa.

Vì vậy phải chuẩn hóa và xác thực trước khi thực hiện thao tác với dict.

## 6. Phân tích độ phức tạp

Gọi `n` là số thành viên.

### List

Tra cứu bằng vòng lặp có độ phức tạp:
- Tốt nhất: O(1), nếu phần tử đầu tiên khớp.
- Trung bình: O(n), nếu vị trí cần tìm phân bố đều.
- Xấu nhất: O(n), nếu phần tử cuối hoặc không tồn tại.

Với 200.000 thành viên, trung bình một lần tra cần khoảng 100.000 phép so sánh phần tử (nếu luôn tìm thấy và vị trí phân bố đều). Với 100.000 lượt tra, ước lượng khoảng:

`100.000 × 100.000 = 10.000.000.000` phép so sánh.

Nếu có cả số không tồn tại, các lượt đó có thể phải duyệt đủ 200.000 phần tử.

### Dict

Tra cứu khóa dict có độ phức tạp trung bình O(1), nhờ hàm băm xác định vị trí lưu trữ. Vì vậy 100.000 lượt tra thường cần khoảng 100.000 lần truy cập khóa ở mức thuật toán, thay vì hàng tỷ phép so sánh tuần tự.

Trường hợp xấu khi va chạm hash nghiêm trọng có thể lên O(n), nhưng trong sử dụng thông thường dict cung cấp hiệu năng tra cứu trung bình O(1).

### Lưu ý về benchmark

Mốc 2 giây là yêu cầu đo hiệu năng trên máy chạy kiểm thử, không thể chứng minh chỉ bằng Big-O. Cần benchmark bằng dữ liệu và môi trường thực tế. Không được dùng vòng lặp duyệt toàn bộ dict/list cho từng lượt tra cứu.

## 7. Các nguyên tắc bảo đảm dữ liệu

1. Chuẩn hóa và xác thực số điện thoại trước khi dùng làm khóa.
2. Kiểm tra thành viên tồn tại trước khi cập nhật điểm.
3. Kiểm tra toàn bộ điều kiện số tiền/số điểm trước khi thay đổi dict.
4. Chỉ cộng hoặc trừ điểm sau khi dữ liệu hợp lệ.
5. Hủy thẻ bằng `del members[phone]`.
6. Hàm nghiệp vụ không gọi `input()` hoặc `print()`.
7. Vòng lặp menu chỉ kết thúc khi chọn `6` hoặc luồng nhập đóng.
