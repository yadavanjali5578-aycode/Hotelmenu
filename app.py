def task():
    task = [] #empty list
    print("----WELCOME TO THE TASK MANAGEMENT APP----")

    total_task = int(input("Enter how many task you want to add = ")) #5
    for i in range(1,total_task+1):
        task_name = input(f"Enter task {i} = ")#enter task 3 =
        task.append(task_name)

    print(f"Today's tasks are\n{task}")

    while True:
        operation = int(input("Enter \n1-Add\n2-update\n3-Delete\n4-view\n5-Exit/Stop/"))
        if operation == 1:
            add = input("Enter task you want to add = ")
            task.append(add)
            print(f"Task{add} has been successfully added...")

        elif operation == 2:
            updated_val = input("Enter the task name you want to update = ")
            if updated_val in task:
                up = input("Enter new task = ")
                ind = task.index(updated_val)#2
                task[ind] = up
                print(f"updated task {up}")

        elif operation == 3:
            del_val = input("Enter the task name you want to delete = ")
            if del_val in task:
                ind = task.index(del_val)#3
                del task[ind] 
                print(f"Task{del_val} has been deleted...")

        elif operation == 4:
            print(f"Total tasks = {task}")

        elif operation == 5:
            print("closing the program....")
            break
        else:
            print("Invalid Input")

task()