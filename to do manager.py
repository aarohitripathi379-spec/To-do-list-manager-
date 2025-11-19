import json
import os
from datetime import datetime

FILE = "tasks.json"


# -------------------------------------------
# Load tasks from JSON file
# -------------------------------------------
def load_tasks():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return {}


# -------------------------------------------
# Save tasks to JSON file
# -------------------------------------------
def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=4)


# -------------------------------------------
# Add a task for a specific date
# -------------------------------------------
def add_task(tasks):
    date = input("Enter date (YYYY-MM-DD): ")

    # Validate date
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("\n❌ Invalid date format!\n")
        return

    task = input("Enter your task: ")

    if date not in tasks:
        tasks[date] = []

    tasks[date].append({"task": task, "completed": False})

    print("\n✔ Task added successfully!\n")


# -------------------------------------------
# View tasks for a specific date
# -------------------------------------------
def view_tasks_by_date(tasks):
    date = input("Enter date (YYYY-MM-DD): ")

    if date not in tasks or len(tasks[date]) == 0:
        print("\nNo tasks for this date.\n")
        return

    print(f"\n--- Tasks on {date} ---")
    for i, t in enumerate(tasks[date], 1):
        status = "✔ Completed" if t["completed"] else "❗ Pending"
        print(f"{i}. {t['task']}  —  {status}")
    print()


# -------------------------------------------
# View all tasks
# -------------------------------------------
def view_all_tasks(tasks):
    if not tasks:
        print("\nNo tasks found.\n")
        return

    print("\n--------- All Tasks ---------")
    for date, task_list in tasks.items():
        print(f"\n📅 {date}:")
        for i, t in enumerate(task_list, 1):
            status = "✔ Completed" if t["completed"] else "❗ Pending"
            print(f"  {i}. {t['task']} — {status}")
    print()


# -------------------------------------------
# Mark a task as completed
# -------------------------------------------
def mark_completed(tasks):
    date = input("Enter date (YYYY-MM-DD): ")

    if date not in tasks:
        print("\nNo tasks found for this date.\n")
        return

    view_tasks_by_date(tasks)
    try:
        index = int(input("Enter task number to mark completed: ")) - 1
        tasks[date][index]["completed"] = True
        print("\n✔ Task marked as completed!\n")
    except:
        print("\n❌ Invalid input!\n")


# -------------------------------------------
# Delete a task
# -------------------------------------------
def delete_task(tasks):
    date = input("Enter date (YYYY-MM-DD): ")

    if date not in tasks:
        print("\nNo tasks found for this date.\n")
        return

    view_tasks_by_date(tasks)

    try:
        index = int(input("Enter task number to delete: ")) - 1
        tasks[date].pop(index)
        print("\n🗑️ Task deleted successfully!\n")
    except:
        print("\n❌ Invalid input!\n")


# -------------------------------------------
# MAIN MENU
# -------------------------------------------
def main():
    tasks = load_tasks()

    while True:
        print("========== 📝 DAILY TO-DO LIST MANAGER ==========")
        print("1. Add Task")
        print("2. View Tasks by Date")
        print("3. View All Tasks")
        print("4. Mark a Task as Completed")
        print("5. Delete a Task")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_task(tasks)
            save_tasks(tasks)

        elif choice == "2":
            view_tasks_by_date(tasks)

        elif choice == "3":
            view_all_tasks(tasks)

        elif choice == "4":
            mark_completed(tasks)
            save_tasks(tasks)

        elif choice == "5":
            delete_task(tasks)
            save_tasks(tasks)

        elif choice == "6":
            print("\nGoodbye! 👋")
            break

        else:
            print("\n❌ Invalid choice! Try again.\n")


if __name__ == "__main__":
    main()
