original_invoice = int(input("nhập tổng tiền hóa đơn ban đầu: "))

if original_invoice >= 500000 :
    total_price = original_invoice * 0.1
else :
    
    total_price = 0
    
print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE---")
print(f"số tiền được giảm giá: {total_price} VNĐ\n tổng tiền khách phải trả: {original_invoice - total_price}")
