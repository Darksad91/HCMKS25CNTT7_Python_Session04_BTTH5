# Khởi tạo các biến hệ thống
index = 1
total = 0
count_bill = 0
count_big_bill = 0

print("--- HỆ THỐNG QUẢN LÝ DOANH THU RIKKEI STORE ---")

while True:
    customer_bill = int(input(f"Khách hàng {index} - Nhập vào giá trị hoá đơn (VND): "))
    
    total += customer_bill
    count_bill += 1
    
    if customer_bill >= 1000000:
        count_big_bill += 1
        
    index += 1
    
    continue_choose = str(input("Có muốn nhập tiếp không? (C/K): ")).strip().lower()
    if continue_choose == "k":
        print("\n[Hệ thống] Đang đóng ca làm việc và xuất báo cáo...")
        break

if count_bill > 0:
    percentage_big_bill = (count_big_bill / count_bill) * 100
else:
    percentage_big_bill = 0.0

print("\n" + "="*15 + " BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE " + "="*15)
print(f"Tổng hoá đơn đã xử lý        : {count_bill} hoá đơn")
print(f"Tổng doanh thu ngày hôm nay  : {total:,} VND")
print(f"Tổng hoá đơn lớn (>= 1M)     : {count_big_bill} hoá đơn")
print(f"Tỉ lệ hoá đơn lớn đạt        : {percentage_big_bill:.2f}%")
print("="*72)