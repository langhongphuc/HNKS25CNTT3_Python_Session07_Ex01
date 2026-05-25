# (1) Phân tích lỗi
# Vì sao student_name.strip() không làm thay đổi trực tiếp biến student_name?
#     Vì student_name đã tồn tại giá trị trước khi có .strip() nên không bị thay đổi

# Vì sao student_name.title() không tạo ra kết quả "Nguyen Van A" trong chương trình hiện tại?
#     Vì student_name đã tồn tại giá trị trước khi có .title() nên không bị thay đổi

# Vì sao student_code.upper() không làm mã học viên chuyển thành chữ hoa?
#     Vì student_code đã tồn tại giá trị trước khi có .upper() nên không bị thay đổi

# Vì sao email.lower() không làm email chuyển thành chữ thường?
#     Vì email đã tồn tại giá trị trước khi có .lower() nên không bị thay đổi

# Muốn các phương thức xử lý chuỗi có hiệu lực, cần làm gì?
#     Phải gán lại kết quả vào biến mới


# (2) Sửa lỗi
# Viết lại source code đúng chuẩn.
# Đảm bảo hệ thống chuẩn hóa chính xác theo yêu cầu:

student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

new_student_name = student_name.strip().title()

new_student_code = student_name.strip().upper()

new_email = student_name.strip().lower()

print("Họ tên:", new_student_name)
print("Mã học viên:", new_student_code)
print("Email:", new_email)