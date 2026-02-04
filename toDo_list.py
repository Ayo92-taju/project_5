tasks = []
print("\nWelcome to your To-do List app")
while True:
    print("\nPlease select an option: ")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Check task")
    print("4. Exit\n")
    choice = int(input())
    
    if choice == 1:
        task_title = input("Enter new task: ")
        task = {"Title": task_title, "Completed": False}
        tasks.append(task)
        print("Task added")
        continue
        
    if choice == 2:
        if not tasks:
            print("No tasks entererd")
        else:
            print("Your Tasks:")
            for i, task in enumerate(tasks, start = 1):
                status = "✓" if task["Completed"] else ""
                print(f"{i}. [{status}] {task["Title"]}")
            continue
        
    if choice == 3:
        if not tasks:
            print("No tasks entered")
        else:
            while True:
                print("These are your tasks: ")
                for i, task in enumerate(tasks, start = 1):
                    print(f"{i}. [{status}] {task["Title"]}")
                comp = int(input("What task have you completed? "))
                if comp > 0 and comp <= len(tasks):
                    tasks[comp - 1]["Completed"] = True
                    print("Task Completed!")
                    for i, task in enumerate(tasks, start = 1):
                        status = "✓" if task["Completed"] else ""
                        print(f"{i}. [{status}] {task["Title"]}")
                    break
                elif comp == 0:
                    print("No task completed")
                    break
                else:
                    print("Please enter the number of the task completed")
                    continue

    if choice == 4:
        break