for kiosk in range (1,4):
    print(f"hồ sơ nhân viên số {kiosk}")
    id = input("mã nhân viên: ")
    name = input("họ và tên nhân viên: ")
    room = input("phòng ban công tác: ")
    print("---------------")
    
    print(f"mã nhân viên: {id}\ntên nhân viên: {name}\nphòng ban công tác: {room}")
    if id.strip() == "" :
        print("dữ liệu mã không hợp lệ! hủy bỏ tạo hồ sơ cho nhân viên này")
    elif name.strip() == "" :
        print("dữ liệu tên không hợp lệ! hủy bỏ tạo hồ sơ cho nhân viên này")
print ("ĐÃ HÒA TÁC HỒ SƠ CHO NHÂN VIÊN")