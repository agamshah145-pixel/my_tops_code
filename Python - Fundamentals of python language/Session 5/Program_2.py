dish = ["veg sandwich", "Masala Dosa", "Idli Sambhar", "Aloo Paratha", "Pav Bhaji", "Medu Vada", "Poha", "uttapam"]
price = [100, 115, 90, 50, 120, 60, 45, 35]
total = 0
costly_count = 0

for i in price :
    total = total + i
    if i > 60 :
        costly_count = costly_count + 1
print("Total Price is ", total)
print("Total cost which price is 60 above is ", costly_count)