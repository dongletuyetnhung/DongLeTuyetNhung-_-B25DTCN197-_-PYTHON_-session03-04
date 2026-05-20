print("---- HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ----")

while True :
    quantity = int(input(" vui lòng nhập số lượng nhân sự mới trong tháng này: "))
    if quantity < 0 or quantity == 0 :
        print("[LỖI] số lượng không hợp lệ! vui lòng nhập một con số lớn hơn 0.")
    else:
        print(f"[THÀNH CÔNG] đã ghi nhận yêu cầu cấp phát tài sản cho {quantity} nhân sự mới!")
        break
print("CHƯƠNG TRÌNH ĐÃ KẾT THÚC")