shelf = ["Python Basics",
        "Learn HTML",
        "CSS Mastery",
        "JavaScript Guide",
        "Data Science",
        "AI Revolution",
        "Web Development",
        "Computer World"]

while True :
    print("-----LIBRARY MENU-----")
    print("1. Show Shelf")
    print("2. Issue a book")
    print("3. Exit")

    choice = int(input("Enter your choice : "))

    if choice == 1 :
        print("Available Books are : ", shelf)

    elif  choice == 2 :
        title = input("Enter the book name : ")

        if title in shelf :
            shelf.remove(title)
            print("Your Book issued successfully.")
        else :
            print("Book is not available on shelf.")

    elif choice == 3 :
        print("Thank You...")
        break
    else :
        print("Invalid choice.")
