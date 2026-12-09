customer_name = input("Enter your name : ")
item_name = input("Enter the item name : ")
qty = int(input("Enter your quantity bought : "))
price = float(input("Enter price per unit : "))

item_amount = price * qty 
gst = (item_amount * 5) / 100
final_total = int(item_amount + gst)

print(f"Total amount is {final_total}" + f" GST (5%) : {gst}")

#Enter price per unit : 45.50
#Enter your quantity bought : 4
#Total amount is 191 GST (5%) : 9.1
#Enter price per unit : 150
#Enter your quantity bought : 2 
#Total amount is 315 GST (5%) : 15.0