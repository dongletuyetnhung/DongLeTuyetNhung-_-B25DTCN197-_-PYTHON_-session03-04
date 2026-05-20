print("------PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG------")
total_budget = 0
for employee_number in range(1,4) :
    print("đang xử lý nhân viên số: ",employee_number)
    salary = int(input("nhập mức lương (VNĐ): "))
    total_budget = total_budget + salary
print (f"=> kết quả: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ: {total_budget} VNĐ ")

# hệ thống bị lỗi logic là khai báo biến total_budget bên trong vòng lặp for
# khi khai báo biến total_budget bên trong for sẽ làm cho mỗi lần lặp đều lấy giá trị được gán của biến đó 
# do đó kết quả cuối cùng sẽ là mức lương của nhân viên thứ 3 chứ không phải tổng mức lương của 3 nhân viên 