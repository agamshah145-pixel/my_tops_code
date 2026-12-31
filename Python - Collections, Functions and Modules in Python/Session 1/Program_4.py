members = [
    ["Agam", 25, "Ahmedabad", 5000, True],
    ["Afzal", 24, "Viramgam", 4000, False],
    ["Hadi", 21, "Bhavnagar", 6000, True],
    ["Mitansh", 22, "Kalol", 3000, False],
    ["Jay", 23, "Mehsana", 3500, True],
    ["Rahul", 27, "Surat", 9000, True],
]

while True :
    print("1. Show all")
    print("2. Update fee by name")
    print("3. Remove by name")
    print("4. Exit")
    choice = int(input("Enter your choice : "))

    if choice == 1 :
        for mem in members :
            print("Name : ", mem[0], "| Age : ", mem[1], "| City : ", mem[2], "| Fee : ", mem[3], "| Status : ", mem[4],)

    elif choice == 2 :
        name = input("Enter the name for update fee : ")
        new_fee = int(input("Enter the new fee : "))
        found = False
        for i in range (len(members)) :
            if members[i][0] == name :
                members[i][3] = new_fee
                print("New fee updated for", name)
                found = True
        if found == False :
            print("Member not found.")

    elif choice == 3 :
        name = input("Enter name to remove : ")
        found = False
        for mem in members :
            if mem[0] == name :
                members.remove(mem)
                print("Remove name is", name)
                found = True
        if found == False :
            print("Member not found.")

    elif choice == 4 :
        print("Thank you...")
        break

    else :
        print("Invalid Choice.")




