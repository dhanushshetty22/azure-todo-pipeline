
from task_operations import delete_task, mark_completed

tasks = []
completed_tasks = set()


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
        print("3. Delete Task")
        print("4. Mark Task as Completed")
        print("5. Exit")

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
                    status = "[Completed]" if (i - 1) in completed_tasks else "[Pending]"
                    print(f"{i}. {task} - {status}")

        elif choice == "3":
            if not tasks:
                print("No tasks available to delete")
            else:
                for i, task in enumerate(tasks, start=1):
                    print(f"{i}. {task}")

                number = int(input("Enter task number to delete: "))
                print(delete_task(tasks, completed_tasks, number))

        elif choice == "4":
            if not tasks:
                print("No tasks available to complete")
            else:
                for i, task in enumerate(tasks, start=1):
                    status = "[Completed]" if (i - 1) in completed_tasks else "[Pending]"
                    print(f"{i}. {task} - {status}")

                number = int(input("Enter task number to complete: "))
                print(mark_completed(tasks, completed_tasks, number))

        elif choice == "5":
            print("Thank you for using To-Do List!")
            break

        else:
            print("Invalid choice. Try again.")
