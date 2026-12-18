
tasks = []


def add_task(task):
    if task.strip():
        tasks.append(task)
        return "Task added successfully"
    return "Task cannot be empty"


def view_tasks():
    return tasks


if __name__ == "__main__":

    print("================================")
    print("       TO-DO LIST APPLICATION")
    print("================================")

    while True:
        print("\n1. Add Task")
        print("2. View Tasks")
        print("3. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            task = input("Enter your task: ")
            print(add_task(task))

        elif choice == "2":
            print("\nYOUR TASKS")

            if not view_tasks():
                print("No tasks available")
            else:
                for i, task in enumerate(view_tasks(), start=1):
                    print(f"{i}. {task}")

        elif choice == "3":
            print("Thank you for using To-Do List!")
            break

        else:
            print("Invalid choice. Try again.")
