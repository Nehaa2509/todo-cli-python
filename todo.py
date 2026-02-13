# todo.py

FILENAME = "tasks.txt"


def load_tasks():
    try:
        with open(FILENAME, "r") as file:
            return [line.strip() for line in file]
    except FileNotFoundError:
        return []


def save_tasks(tasks):
    with open(FILENAME, "w") as file:
        for task in tasks:
            file.write(task + "\n")


def add_task(tasks):
    task = input("Enter new task: ")
    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully.")


def view_tasks(tasks):
    if not tasks:
        print("No tasks found.")
    else:
        print("\nYour Tasks:")
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")


def remove_task(tasks):
    view_tasks(tasks)
    if tasks:
        try:
            task_number = int(input("Enter task number to remove: "))
            removed = tasks.pop(task_number - 1)
            save_tasks(tasks)
            print(f"Removed: {removed}")
        except (ValueError, IndexError):
            print("Invalid task number.")


def main():
    tasks = load_tasks()

    while True:
        print("\n--- To-Do List Application ---")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Remove Task")
        print("4. Exit")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            remove_task(tasks)
        elif choice == "4":
            print("Exiting To-Do App.")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
with open("file.txt", "w") as file:
    file.write("text")
with open("file.txt") as f:
    for line in f:
        print(line)
