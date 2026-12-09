info=[{"name":"Alice","phone":"1234567890"}, {"name":"Bob","phone":"1234567899"}]

while True:

    i=input("enter your choice add or view or search or exit: ")

    if i == "add":

        print("Enter the name and the contact of the person: ")

        name=input("Name: ")

        phone=input("Phone: ")

        if len(phone) != 10 or not phone.isdigit():

            print("Phone no. is inavlid")

            continue

        info.append({"name":name, "phone":phone})

        print("name and contact added succesfully")

    elif i == "view":

        for i in info:

            print(i)

    elif i == "search":

        s_name=input("Enter the name to search: ")

        for i in info:

            if i["name"].lower()==s_name.lower():

                print(i)

            else:

                print("Phone not found")

    elif i == "exit":

        print("You are now exited")

        break

    else:

        print("Invalid choice")