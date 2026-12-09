distance = float(input("Enter the journey distance in km : "))
travel_class = input("SL, 3A or 2A : ")
age = int(input("Enter your age : "))

sl_distance = 0.80 * distance 
per = sl_distance * 0.40
per1 = sl_distance * 0.50

if (travel_class == "SL") :
   if (age >= 60) :
      print("Fare : ", sl_distance - per)
if (travel_class == "SL") :
    if (age <= 12) :
         print("Fare : ", sl_distance - per1)
if (travel_class == "SL") :
         if (age > 12 and age < 60) :
            print("Fare : ", sl_distance) 
elif (travel_class == "3A") :
    print("Fare : ", 2.10 * distance)
elif (travel_class == "2A") :
    print("Fare : ", 3.00 * distance)
else :
    print("Error for another class.")

      

