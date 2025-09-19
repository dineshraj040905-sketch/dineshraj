l = []
while True:
    print("1. List of books")
    print("2. Remove Book")
    print("3. Add Book")
    print("4. Exit")
    a = int(input("Enter your choice: "))
    if a == 1:
        print("The list of books:", l)
    elif a == 2:
        b = input("Enter the name of the book to remove: ")
        if b in l:
            l.remove(b)
            print("The book", b, "has been removed from the list")
        else:
            print("Book not found in the list.")
    elif a == 3:
        c = input("Enter the book to add: ")
        l.append(c)
        print("The book", c, "has been added to the list.")
    elif a == 4:
        print("Exited.")
        break
    else:
        print("Invalid option. Please choose 1 to 4.")
