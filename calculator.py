class Calculator:

    def add(self, a ,b):

        return (a+b)

    def sub(self, a,b):

        return (a-b)

    def pow(self, a, b):

        return (a**b)

    def mul(self, a, b):

        return (a*b)

    def div(self, a, b):

        try:

            return a/b

        except ZeroDivisionError:

            return "cannot divide with 0"


cal= Calculator()

while True:

    i=input("enter your choice add or sub or pow or mul or div or exit: ")

    if i == "exit":

        print("You are now exited")

        break

    try:

        a=int(input("Enter 1st number: "))

        b=int(input("Enter 2nd number: "))

        if i=="add":

            print("Result: ", cal.add(a,b))

        elif i=="sub":

            print("Result: ", cal.sub(a,b))

        elif i=="pow":

            print("Result: ", cal.pow(a,b))

        elif i=="mul":

            print("Result: ", cal.mul(a,b))

        elif i=="div":

            print("Result: ", cal.div(a,b))

        else:

            print("Invalid operation ")

    except ValueError:

        print("Enter valid numbers")