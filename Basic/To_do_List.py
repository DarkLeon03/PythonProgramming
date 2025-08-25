tasks = []

while True:
    print("\nChoose an operation:")
    print("1. Add a task")
    print("2. View tasks")
    print("3. Remove a task")
    print("4. Exit")

    choice = input("Enter your choice (1/2/3/4): ")

    if choice == "1":
        add_task = input("Enter your task: ")
        tasks.append(add_task)
        print("Task added!")

    elif choice == "2":
        if tasks:
            print("All tasks:")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")
        else:
            print("No tasks yet.")

    elif choice == "3":
        if tasks:
            print("All tasks:")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")
            item_to_remove = input("Enter the exact task you want to remove: ")
            if item_to_remove in tasks:
                tasks.remove(item_to_remove)
                print("Task removed.")
            else:
                print(f"'{item_to_remove}' is not in the list.")
        else:
            print("No tasks to remove.")

    elif choice == "4":
        print("Exiting the To-Do list. Goodbye!")
        break

    else:
        print("Invalid choice. Please select from 1 to 4.")

    print("\n-----------------------\n")
