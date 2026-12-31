items = ["Basmati Rice", "Toor Dal", "Sugar", "Tea Powder", "Cooking Oil", "Salt", "Biscuits", "Atta"]
prices = [112.75, 149.5, 49.5, 245.0, 189.25, 22.5, 35.75, 58.4]
qty = [2, 1, 3, 1, 2, 4, 5, 2]

for item, price, q in zip(items, prices, qty) :
    print(f"{item} : {price} x {q} = Rs. {round(price * q, 2)}")
