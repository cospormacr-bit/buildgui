stack = []

def show_stack():
    if not stack:
        print("/nStack is empty!")
    else:
        print("/nCurrent Stack (top -> Bottom):")
        for item in reversed(stack):
            print(" |", item)
        print(" ----")

while True:
    print("/nChoose an option:")
    print("1. Push (Add plate)")
    print("2. Pop (Remove top plate)")
    print("3. Peek (See top plate)")
    print("4. Exit")

    choice =input("Enter choice: ")

    if choice == "1":
        plate = input("Enter plate name/number: ")
        stack.append(plate)
        print(f"{plate} added to stack")
        show_stack()

    elif choice =="2":
        if not stack:
            print("Cannot pop! Stack is empty.")
        else:
            removed = stack.pop()
            print(f"Removed {removed} from stack")
            show_stack()

    elif choice =="3":
        if not stack:
            print("Stack is empty.")
        else:
            print(f"Top plate is: {stack[-1]}")

    elif choice =="4":
        print("Goodbye! You learned Stack!")
        break

    else:
        print("Invalid choice. Try again.")