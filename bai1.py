total_money = int(input("Nhập tổng số tiền:"))
cost = 0 
if(total_money >= 500_000): 
    cost = total_money-total_money*0.1 
else: 
    cost = total_money 
print("--Hóa đơn thanh toán --")
print(f"Số tiền giảm giá:{total_money*0.1}VNĐ")
print(f"số tiền phải trả:{cost}VNĐ")
