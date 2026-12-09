customer_name = input("Enter your name : ")
item_name = input("Enter the item name : ")
qty = int(input("Enter your quantity bought : "))
price = float(input("Enter price per unit : "))

print("Customer name is {}, item name is {} and total price is {}.".format(customer_name, item_name, price * qty))