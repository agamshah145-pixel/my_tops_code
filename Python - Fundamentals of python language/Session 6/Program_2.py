volunteer_code = "FEST26"
attempts = 0
unlocked = False

while attempts < 3 and unlocked == False :
    volunteer_code = input("Enter the volunteer code : ")
    attempts += 1
    if volunteer_code == "FEST26" :
        unlocked = True

if unlocked == True :
    print("Gate Unlocked.")
else :
    print("Gate locked.")


