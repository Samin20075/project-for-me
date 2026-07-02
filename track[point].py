"""Simple CLI Task Manager

This low-level Python project stores tasks in a text file and lets
you add, list, complete, and remove tasks using a menu.
"""

from pathlib import Path

TASKS_FILE = Path("tasks.txt")


def load_tasks():
    if not TASKS_FILE.exists():
        return []
    with TASKS_FILE.open("r", encoding="utf-8") as file:
        tasks = [line.strip() for line in file if line.strip()]
    return tasks


def save_tasks(tasks):
    with TASKS_FILE.open("w", encoding="utf-8") as file:
        file.write("\n".join(tasks) + ("\n" if tasks else ""))


def show_tasks(tasks):
    if not tasks:
        print("No tasks yet. Add one from the menu.")
        return
    print("\nYour Tasks:")
    for idx, task in enumerate(tasks, start=1):
        print(f" {idx}. {task}")
    print()


def add_task(tasks):
    task = input("Enter a new task: ").strip()
    if not task:
        print("Task cannot be empty.")
        return tasks
    tasks.append(task)
    save_tasks(tasks)
    print("Task added.")
    return tasks


def complete_task(tasks):
    if not tasks:
        print("Nothing to complete. Add tasks first.")
        return tasks
    show_tasks(tasks)
    try:
        index = int(input("Enter task number to mark complete: "))
        if 1 <= index <= len(tasks):
            completed = tasks.pop(index - 1)
            save_tasks(tasks)
            print(f"Completed: {completed}")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")
    return tasks


def remove_task(tasks):
    if not tasks:
        print("Nothing to remove. Add tasks first.")
        return tasks
    show_tasks(tasks)
    try:
        index = int(input("Enter task number to remove: "))
        if 1 <= index <= len(tasks):
            removed = tasks.pop(index - 1)
            save_tasks(tasks)
            print(f"Removed: {removed}")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")
    return tasks


def main():
    tasks = load_tasks()
    while True:
        print("\n=== Task Manager ===")
        print("1. Show tasks")
        print("2. Add a task")
        print("3. Complete a task")
        print("4. Remove a task")
        print("5. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            tasks = add_task(tasks)
        elif choice == "3":
            tasks = complete_task(tasks)
        elif choice == "4":
            tasks = remove_task(tasks)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
