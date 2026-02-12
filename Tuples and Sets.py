numbers = (10, 20, 30, 20, 40, 10, 50, 30)

while True:
    print("\n" + "=" * 40)
    print(" TUPLE OPERATIONS MENU ")
    print("=" * 40)
    print("1. Display Tuple")
    print("2. Show Unique Values (Set)")
    print("3. Show Sorted Unique Values")
    print("4. Count Unique Values")
    print("5. Exit")
    print("=" * 40)

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        print("\nTuple:", numbers)

    elif choice == "2":
        unique = set(numbers)
        print("\nUnique Values:", unique)

    elif choice == "3":
        unique = sorted(set(numbers))
        print("\nSorted Unique Values:", unique)

    elif choice == "4":
        unique = set(numbers)
        print("\nCount of Unique Values:", len(unique))

    elif choice == "5":
        print("\nExiting program... Thank you!")
        break

    else:
        print("\nInvalid choice! Please try again.")
