# 1. Input (Dữ liệu đầu vào)
# a. Lựa chọn menu
# Người dùng nhập: 1, 2, 3, 4
# Kiểu dữ liệu: int
# Ý nghĩa:
# 1 -> Hiển thị danh sách đơn hàng
# 2 -> Thêm đơn hàng mới
# 3 -> Xóa đơn hàng theo mã
# 4 -> Thoát chương trình
# b. Mã đơn hàng mới
# Ví dụ: ge004
# Sau khi xử lý: GE004
# Kiểu dữ liệu: str
# Hệ thống sử dụng:
# strip().upper()
# để chuẩn hóa dữ liệu.
# c. Mã đơn hàng cần xóa
# Ví dụ: ge002
# Sau khi chuẩn hóa: GE002
# 2. Output (Dữ liệu đầu ra)
# Ví dụ hiển thị danh sách:

# Danh sach don hang hien tai:
# 1. GE001
# 2. GE002
# 3. GE003
# Hoặc:
# Danh sách đơn hàng hiện đang trống.

# Đề xuất giải pháp
# 1. Sử dụng vòng lặp while True
# Chương trình cần chạy liên tục cho đến khi người dùng chọn thoát:
# while True:

# 2. Sử dụng match-case
# Dùng để xử lý menu rõ ràng hơn:
# match choice:

# 3. Hiển thị danh sách đơn hàng
# Dùng:
# enumerate()
# để đánh số thứ tự.

# 4. Thêm đơn hàng mới
# Dùng:
# append()
# để thêm vào cuối danh sách.
# Kết hợp:
# strip().upper()
# để chuẩn hóa dữ liệu.

# 5. Xóa đơn hàng
# Kiểm tra:
# if input_code_order_remove in order_list
# Sau đó dùng:
# remove()
# để xóa theo giá trị.

# 6. Kiểm tra dữ liệu nhập sai
# Nếu người dùng nhập ngoài phạm vi 1-4:
# case _:
# sẽ hiển thị thông báo lỗi.
# Thiết kế thuật toán (Pseudocode)
# Khởi tạo order_list

# Lặp vô hạn:
#     Hiển thị menu
#     Nhập lựa chọn

#     Nếu chọn 1:
#         Nếu danh sách rỗng:
#             Báo danh sách trống
#         Ngược lại:
#             Hiển thị toàn bộ đơn hàng

#     Nếu chọn 2:
#         Nhập mã đơn hàng mới
#         Chuẩn hóa dữ liệu
#         Thêm vào danh sách

#     Nếu chọn 3:
#         Nhập mã đơn hàng cần xóa
#         Nếu tồn tại:
#             Xóa đơn hàng
#         Ngược lại:
#             Báo không tìm thấy

#     Nếu chọn 4:
#         Thoát chương trình

#     Nếu nhập sai:
#         Báo lỗi

# code triển khai:
order_list = ["GE001", "GE002", "GE003"]

while True:
    choice = int(input("""\n\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Thêm đơn hàng mới
3. Xóa đơn hàng theo mã
4. Thoát chương trình
Nhập lựa chọn của bạn: """))
    match choice:
        case 1:
            if order_list == []:
                print("Danh sách đơn hàng hiện đang trống.")         
            else:
                print("Danh sách đơn hàng hiện tại:")
                for index, value in enumerate(order_list, 1):
                    print(f"{index}. {value}")
        case 2:
            input_code_order = input("Nhập mã đơn hàng mới: ").strip().upper()
            order_list.append(input_code_order)
        case 3:
            input_code_order_remove = input("nhập mã đơn hàng cần xóa: ").strip().upper()
            if input_code_order_remove in order_list:
                order_list.remove(input_code_order_remove)
                print(f"Đã xóa đơn hàng: {input_code_order_remove}")
            else:
                print("Không tìm thấy mã đơn hàng cần xóa")
        case 4:
            print("Thoát chương trình.")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")