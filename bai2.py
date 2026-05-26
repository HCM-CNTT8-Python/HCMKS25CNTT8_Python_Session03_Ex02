# Sau khi in cảnh báo xong, chương trình vẫn chạy tiếp xuống dưới:
# Nên dù working_days = 0 thì vẫn gửi thông báo thưởng 0 VND.
# code đúng
print("--- Hệ thống gửi email thưởng tết ---")

for employee_number in range(1,4):
    print("--- Đang xử lý nhân viên số", employee_number,"---")

    working_days = int(input("Nhập số ngày công trong tháng: "))

    if working_days == 0:
        print("Cảnh báo: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")
        continue
    
    bonus_amount = working_days * 200000
    print("-> Đã gửi email: Chức mừng nhận được", bonus_amount, "VND tiền thưởng!")
    print("---------------------------------------\n")

print("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")