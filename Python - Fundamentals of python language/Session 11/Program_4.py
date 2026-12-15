stock = {"Hammer" : 25, "Screwdriver" : 8, "Pilers" : 40, "Wrench" : 6, "Nails" : 80, "Paint Brush" : 15}

prices = {"Hammer" : 250, "Screwdriver" : 120, "Pilers" : 180, "Wrench" : 300, "Nails" : 90, "Paint Brush" : 60}

print("Current stock:")
for item, units in stock.items():
    print(item, "\t", units)

while True :
    print("1. Sale")
    print("2. Exit")
    print("3. Restock")
    print("4. Report")

    choice = int(input("Enter Your choice : "))

    if choice == 1 :
        item = input("Enter your item : ")
        quantity = int(input("Enter the quantity : "))
        if item in stock :
            if stock[item] >= quantity :
                stock[item] = stock[item] - quantity
                bill = quantity * prices[item]
                print("Sold : ", quantity, item, "Bill: Rs.", bill)
            else :
                print("Not enough stock.")
        else :
            print("Not available.")

    elif choice == 2 :
        print("Good Bye...")
        break

    elif choice == 3 :
        item = input("Enter your item : ")
        units = int(input("Enter the units : "))
        if item in stock :
            stock[item] = stock[item] + units
        else :
            price = int(input("Enter the item price : "))
            stock[item] = units
            stock[item] = price
        print("Updated units of", item, "-", stock[item])

    elif choice == 4 :
        print("Items with fewer than 10 units : ")
        
        for item, units in stock.items():
            if units < 10:
                print(item, "\t", units)

        print("Total units in stock:", sum(stock.values()))

        print("All items : ", ", ".join(stock.keys()))

    else : 
        print("Invalid Choice.")

''' 
Current stock:
Hammer   25
Screwdriver      8
Pilers   40
Wrench   6
Nails    80
Paint Brush      15
1. Sale
2. Exit
3. Restock
4. Report
Enter Your choice : 1
Enter your item : Hammer
Enter the quantity : 5
Sold :  5 Hammer Bill: Rs. 1250

1. Sale
2. Exit
3. Restock
4. Report
Enter Your choice : 3
Enter your item : Pilers
Enter the units : 10
Updated units of Pilers - 50

1. Sale
2. Exit
3. Restock
4. Report
Enter Your choice : 4
Items with fewer than 10 units : 
Screwdriver      8
Wrench   6
Total units in stock: 184
All items :  Hammer, Screwdriver, Pilers, Wrench, Nails, Paint Brush

1. Sale
2. Exit
3. Restock
4. Report
Enter Your choice : 2
Good Bye...'''





        

            




