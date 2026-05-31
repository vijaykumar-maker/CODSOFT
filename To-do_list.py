print("\n===== TO-DO LIST APPLICATION =====\n")

tasks = []

while True:

    print("\nSelect an Option:")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("\nEnter your choice (1-5): ")

    # View Tasks
    if choice == "1":

        if len(tasks) == 0:
            print("\nNo tasks available.")

        else:
            print("\nYour Tasks:")
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")

    # Add Task
    elif choice == "2":

        new_task = input("\nEnter new task: ")
        tasks.append(new_task)

        print("Task added successfully!")

    # Update Task
    elif choice == "3":

        if len(tasks) == 0:
            print("\nNo tasks available to update.")

        else:
            print("\nCurrent Tasks:")
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")

            try:
                task_number = int(input("\nEnter task number to update: "))

                if 1 <= task_number <= len(tasks):

                    updated_task = input("Enter updated task: ")
                    tasks[task_number - 1] = updated_task

                    print("Task updated successfully!")

                else:
                    print("Invalid task number!")

            except ValueError:
                print("Please enter a valid number!")

    # Delete Task
    elif choice == "4":

        if len(tasks) == 0:
            print("\nNo tasks available to delete.")

        else:
            print("\nCurrent Tasks:")
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")

            try:
                task_number = int(input("\nEnter task number to delete: "))

                if 1 <= task_number <= len(tasks):

                    removed_task = tasks.pop(task_number - 1)

                    print(f"Task '{removed_task}' deleted successfully!")

                else:
                    print("Invalid task number!")

            except ValueError:
                print("Please enter a valid number!")

    # Exit
    elif choice == "5":

        print("\nThank You For Using To-Do List Application")
        break

    else:
        print("\nInvalid choice! Please select between 1 and 5.")