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
    print("4. Add book")
    print("5. Remove last title")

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

    elif choice == 4 :
        title = input("Enter the book name : ")
        position = int(input("Enter position : "))

        if position == 0 :
            shelf.insert(0, title) 
        else :
            shelf.append(title)
        print("Book added successfully.")
        print("Updated shelf : ", shelf)

    elif choice == 5 :
        if len(shelf) > 0 :
           removed = shelf.pop()
           print("Removed Book : ", removed)
        else :
           print("Shelf is empty")

    else :
        print("Invalid choice.")
