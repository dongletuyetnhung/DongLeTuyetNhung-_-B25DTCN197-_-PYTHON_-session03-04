print("----- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ------")
for  employee_number in range(1,4) :
    print("đang xử lý nhân viên số: ", employee_number, "---")
    working_day = int(input("nhập số ngày công trong tháng: "))
    if working_day == 0 :
        print("CẢNH BÁO: nhan viên nghỉ cả tháng. Không được xét duyệt thưởng.")
    else :
        bonus_amount = working_day * 200000
        print(f"Đã gửi Email: chúc mừng nhận được {bonus_amount} VNĐ tiền thưởng ")
        print("------------------------------")
print("Đã hoàn tất quả trình duyệt thưởng cho 3 nhân viên ")   