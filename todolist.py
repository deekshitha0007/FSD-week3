def read_():

    try:

        file=open("todos.txt","r")

        tasks=file.readlines()

        file.close()

        return [task.strip() for task in tasks]

    except FileNotFoundError:

        return []


def save_(tasks):

    file=open("todos.txt","w")

    for task in tasks:

        file.write(task+"\n")

    file.close()


def add_(tasks):

    task=input("enter the task: ")

    tasks.append(task)

    save_(tasks)

    print("task added ")


def view_(tasks):

    if len(tasks) ==0:

        print("no tasks found")

    else:

        for task in tasks:

            print(task)


tasks=read_()

while True:

    i = input("Enter your choice add or view or exit: ")

    if i=="add":

        add_(tasks)

    elif i=="view":

        view_(tasks)

    elif i=="exit":

        print("you are now exited")

        break

    else:

        print("invalid choice")