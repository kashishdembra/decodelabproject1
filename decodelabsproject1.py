import sys

sys.stdout.reconfigure(encoding="utf-8")

my_tasks = []


def add_task(task):
    task_record = {
        "id": len(my_tasks) + 1,
        "task": task
    }

    my_tasks.append(task_record)
    print(f"Task added: {task}")


def view_tasks():
    if not my_tasks:
        print("No tasks found.")
        return

    print("\nYour To-Do List")
    print("-" * 30)

    for index, record in enumerate(my_tasks, start=1):
        print(f"{index}. {record['task']}")

    print("-" * 30)


def remove_task(task_number):
    if 1 <= task_number <= len(my_tasks):
        removed = my_tasks.pop(task_number - 1)
        print(f"Removed: {removed['task']}")
    else:
        print("Invalid task number.")


def main():
    while True:
        print("\n===== TO-DO LIST =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Remove Task")
        print("4. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            task = input("Enter task: ").strip()

            if task:
                add_task(task)
            else:
                print("Task cannot be empty.")

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            view_tasks()

            try:
                task_number = int(input("Enter task number to remove: "))
                remove_task(task_number)
            except ValueError:
                print("Please enter a valid number.")

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()