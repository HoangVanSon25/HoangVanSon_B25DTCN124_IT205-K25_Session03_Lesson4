print("---HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI---")

while True:
    user_input = input("Vui lòng nhập số lượng nhân sự mới trong tháng này: ")
    if user_input.isdigit() == False:
        print("[Lỗi] Định dạng không hợp lệ! Vui lòng chỉ nhập số nguyên dương.")
        
    else:
        employee_number = int(user_input)
        if employee_number == 0:
            print("[Lỗi] Số lượng không hợp lệ! Vui lòng nhập một con số lớn hơn 0.")
        else:
            print(f"\n[Thành công] Đã ghi nhận yêu cầu cấp phát tài khoản cho {employee_number} nhân sự mới!")
            print("---CHƯƠNG TRÌNH KẾT THÚC---")
            break
    
# Giải pháp 1: Sử dụng cấu trúc rẽ nhánh if - else kết hợp hàm .isdigit()

# -Nhận dữ liệu ở dạng chuỗi, dùng phương thức .isdigit() kiểm tra Nếu là chuỗi số, tiếp tục ép kiểu sang int để kiểm tra điều kiện lớn hơn 0.

# Giải pháp 2: Sử dụng vòng lặp while kiểm tra trực tiếp điều kiện chuỗi số

# -Đặt điều kiện vòng lặp chạy chừng nào chuỗi nhập vào chưa thỏa mãn là số hoặc số đó chưa lớn hơn 0.