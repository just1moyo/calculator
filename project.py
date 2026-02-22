print("what to do")
tasks = []

# call action 
def displaymenu():
    print("\n1. Add Task")
    print("2. Edit Task")
    print("3. Delete Task")
    print("4. Exit the app")
while True:
    displaymenu()
    choice = input("Select an option: ")
    if choice == "1":
        print("You chose to add task")
        task = input("Enter task: ")
        tasks.append(task)
        print("Task successfully added.")
    elif choice == '2':
        if tasks:
            for index, task in enumerate(tasks):
                print(f"{index +1} .{task}")
            try:
                task_index = int(input("Enter task index ")) - 1 
                if 0 <= task_index < len(tasks):
                    new_task = input("Enter new task")
                    tasks[task_index] = new_task
                    print("Task edited successfully.")
                else:
                    print("Invalid index.")    
            except ValueError:
                print("Plase enter a valid number")
        else:
            print("no tasks is available. Please add a task first")
    elif choice == "3":
        if tasks:
            for index, task in enumerate(tasks):
                print(f"{index + 1}. {task}")
            try:
                task_index = int(input("Enter task index ")) - 1 
                if 0 <= task_index < len(tasks):
                    tasks.pop(task_index)
                    print("Task deleted succesfully")
                else:
                    print("Invalid index") 
            except ValueError:
                print("Please enter a valid number")        
        else:
            print("No tasks available to delete.")

       
    elif choice == "4":
        print("Exiting the application ")
        break
    else:
        print("Invalid choice. Please select a valid option")                

