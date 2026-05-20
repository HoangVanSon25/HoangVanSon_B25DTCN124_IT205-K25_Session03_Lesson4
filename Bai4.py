print("---HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI---")
while True:
    employee_number = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))
    
    if employee_number <= 0:
        print("[Lỗi] Số lượng không hợp lệ! Vui lòng nhập một con số lớn hơn 0.")
    else:
        print(f"[Thành công] Đã ghi nhận yêu cầu cấp phát tài khoản cho {employee_number} nhân sự mới!")
        print("---CHƯƠNG TRÌNH KẾT THÚC---")
        break