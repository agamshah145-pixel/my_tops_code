distance = float(input("Enter the journey distance in km : "))
travel_class = input("SL, 3A or 2A : ")
age = int(input("Enter your age : "))

if (distance <= 0 or distance >= 3000) :
    print("Enter valid Input!!")
elif (age < 1 or age >= 120) :
    print("Please enter valid age!!")


