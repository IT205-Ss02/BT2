# dùng toán tử OR trong trường hợp này là sai
# luồng code hoạt động khi gặp if chỉ cần thỏa mãn 1 trong 2 điều kiện .
# cần sử dụng toán tử AND để đảm bảo thỏa mãn cà 2 đk

print("HT")
age = int(input("Nhap tuoi :"))
weight = float(input("Nhap can nang :"))

if (age >= 18 and weight >= 50):
    print(" đủ điều kiện !")
else:
    print("ko  đủ điều kiện !") 
    
    
    
    
    
