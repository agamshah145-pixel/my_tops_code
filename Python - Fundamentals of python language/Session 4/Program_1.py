distance = float(input("Enter the journey distance in km : "))
travel_class = input("SL, 3A or 2A : ")

if (travel_class == "SL") :
    print("Fare : ", 0.80 * distance)
elif (travel_class == "3A") :
    print("Fare : ", 2.10 * distance)
elif (travel_class == "2A") :
    print("Fare : ", 3.00 * distance)
else :
    print("Error for another class.")

