total_revenue = 0
count_revenue = 0
for revenue in range(1,8) :
    sale = int(input(f"nhập doanh thu ngày {revenue}: "))
    total_revenue += sale 
    avg_revenue = total_revenue / 7
    if total_revenue >= 5000000 :
        count_revenue += 1
print("--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---")
print(f"tổng doanh thu cả tuần: {total_revenue}\n doanh thu trung bình mỗi ngày: {avg_revenue} VNĐ\n số ngày đạt doanh thu mục tiêu(>= 5000000 VNĐ): {count_revenue} ngày ")