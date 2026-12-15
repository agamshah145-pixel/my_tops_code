travel_class = input("SL, 3A or 2A : ")
distance = float(input("Enter the journey distance in km : "))
age = int(input("Enter your age : "))

if (distance <= 0 or distance >= 3000) :
    print("Enter valid Input!!")
elif (age < 1 or age >= 120) :
    print("Please enter valid age!!")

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


'''
1) SL, 3A or 2A : SL
Enter the journey distance in km : 250
Enter your age : 65
Fare :  120.0

2) SL, 3A or 2A : SL
Enter the journey distance in km : 100
Enter your age : 8
Fare :  40.0

3) Enter the journey distance in km : -50
Enter your age : 30
Enter valid Input!!
Fare :  -150.0

4) SL, 3A or 2A : AC
Enter the journey distance in km : 200
Enter your age : 40
Error for another class.'''

      

