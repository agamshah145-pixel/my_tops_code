items = ["Basmati Rice", "Toor Dal", "Sugar", "Tea Powder", "Cooking Oil", "Salt", "Biscuits", "Atta"]
prices = [112.75, 149.5, 49.5, 245.0, 189.25, 22.5, 35.75, 58.4]
qty = [2, 1, 3, 1, 2, 4, 5, 2]

line_total = []
total_bill = 0
total_gst = 0

for item, price, q in zip(items, prices, qty) :
    gst = (price * q * 5) / 100 
    print(f"{item} :Rs. {round((price * q) + gst, 2)}")
    line_total.append(round((price * q) + gst, 2))
    total_bill = total_bill + (price * q) + gst
    total_gst = total_gst + gst
print("Total bill : ", round(total_bill, 2))
print("Total GST : ", round(total_gst, 2))
print(line_total)

pairs = zip(line_total, items)
ordered = sorted(pairs, reverse=True)

for amount, name in ordered[:3] :
    print(f"{name} : Rs. {amount}")

