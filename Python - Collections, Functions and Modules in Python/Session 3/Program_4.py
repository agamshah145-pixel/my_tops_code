items = ["Basmati Rice", "Toor Dal", "Sugar", "Tea Powder", "Cooking Oil", "Salt", "Biscuits", "Atta"]
prices = [112.75, 149.5, 49.5, 245.0, 189.25, 22.5, 35.75, 58.4]
qty = [2, 1, 3, 1, 2, 4, 5, 2]

premium_items = []

for item, price in zip(items, prices) :
    if price > 100 :
        premium_items.append(item)

print(premium_items)





