expense=[("Coffee", 5.50), ("Tea", 4.40), ("Drink", 10)]

while True:

    i=input("enter your choice add or view or total or exit: ")

    if i == "add":

        print("Enter the description and amount: ")

        d=input("Enter the description: ")

        try:

            a=float(input("Enter the amount: "))

            if a>0:

                expense.append((d,a))

                print("added successfully")

            else:

                print("amount is less than 0")

        except ValueError:

            print("Invalid amount")

    elif i == "view":

        print(expense)

    elif i=="total":

        total=0

        for e in expense:

            total+=e[1]

        print(total)

    elif i == "exit":

        print("You are now exited")

        break

    else:

        print("Invalid choice")