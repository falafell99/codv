"""
Level 2 - Task 1: To-Do List Application
------------------------------------------
A command-line to-do list that lets users add, view, delete,
and mark tasks as complete. All tasks are persisted in a
JSON file so data survives between sessions.
"""

import json
import os

# Path to the JSON file that stores tasks (in the same folder as this script)
TASKS_FILE = os.path.join(os.path.dirname(__file__), "tasks.json")


# ── File helpers ─────────────────────────────────────────────────────────────

def load_tasks():
    """Load tasks from the JSON file. Returns an empty list if file is missing."""
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_tasks(tasks):
    """Persist the current task list to the JSON file."""
    with open(TASKS_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2)


# ── Task operations ──────────────────────────────────────────────────────────

def add_task(tasks, title):
    """Append a new task with the given title (status starts as 'pending')."""
    task = {
        "id": (max(t["id"] for t in tasks) + 1) if tasks else 1,
        "title": title,
        "done": False,
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"✅ Task #{task['id']} added: \"{title}\"")


def list_tasks(tasks):
    """Print all tasks with their ID, status indicator, and title."""
    if not tasks:
        print("No tasks found. Add one with option 1.")
        return

    print("\n──── Your Tasks ────")
    for task in tasks:
        status = "✓" if task["done"] else " "
        print(f"  [{status}] #{task['id']:>3}  {task['title']}")
    print("────────────────────\n")


def mark_done(tasks, task_id):
    """Mark the task with the given ID as completed."""
    for task in tasks:
        if task["id"] == task_id:
            if task["done"]:
                print(f"Task #{task_id} is already marked as done.")
            else:
                task["done"] = True
                save_tasks(tasks)
                print(f"🎉 Task #{task_id} marked as done!")
            return
    # Task ID was not found in the list
    print(f"Error: No task with ID #{task_id} exists.")


def delete_task(tasks, task_id):
    """Remove the task with the given ID from the list."""
    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            removed = tasks.pop(i)
            save_tasks(tasks)
            print(f"🗑️  Deleted task #{task_id}: \"{removed['title']}\"")
            return
    # Trying to delete a task that doesn't exist
    print(f"Error: No task with ID #{task_id} exists.")


# ── UI helpers ───────────────────────────────────────────────────────────────

def get_int_input(prompt):
    """Prompt the user for an integer; re-ask if the input is not a number."""
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("Please enter a valid number.")


def show_menu():
    print("\n===== To-Do List =====")
    print("  1. Add task")
    print("  2. View all tasks")
    print("  3. Mark task as done")
    print("  4. Delete task")
    print("  5. Quit")


# ── Main loop ────────────────────────────────────────────────────────────────

def main():
    tasks = load_tasks()  # Load existing tasks at startup

    while True:
        show_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            title = input("Task title: ").strip()
            if title:
                add_task(tasks, title)
            else:
                print("Task title cannot be empty.")

        elif choice == "2":
            list_tasks(tasks)

        elif choice == "3":
            list_tasks(tasks)
            task_id = get_int_input("Enter task ID to mark as done: ")
            mark_done(tasks, task_id)

        elif choice == "4":
            list_tasks(tasks)
            task_id = get_int_input("Enter task ID to delete: ")
            delete_task(tasks, task_id)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose between 1 and 5.")


if __name__ == "__main__":
    main()
