customer_name = input("Enter your name : ")
item_name = input("Enter the item name : ")
qty = int(input("Enter your quantity bought : "))
price = float(input("Enter price per unit : "))

item_amount = price * qty 
gst = (item_amount * 5) / 100
final_total = item_amount + gst

print(f"Total amount is {final_total}" + f" GST (5%) : {gst}")
