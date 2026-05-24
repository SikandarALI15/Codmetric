import os

FILENAME = "todo_list.txt"

def load_tasks():
    """Requirement 2: Load tasks from a text file using file handling."""
    tasks = []
    if not os.path.exists(FILENAME):
        return tasks
        
    try:
        with open(FILENAME, "r") as file:
            for line in file:
                line = line.strip()
                if line:
                    # Requirement 4: Using string manipulation to parse task and status
                    parts = line.split(" | ")
                    if len(parts) == 2:
                        task_name, status = parts
                        tasks.append({"task": task_name, "completed": status == "Done"})
    except IOError:
        print("Error: Could not read the file.")
    return tasks

def save_tasks(tasks):
    """Requirement 2 & 4: Save tasks to a text file using string manipulation."""
    try:
        with open(FILENAME, "w") as file:
            for t in tasks:
                status = "Done" if t["completed"] else "Pending"
                # Formatting the string to write into the file
                file.write(f"{t['task']} | {status}\n")
    except IOError:
        print("Error: Could not save tasks to the file.")

def add_task(tasks):
    """Requirement 3: Function to add tasks."""
    task_name = input("Enter the task description: ").strip()
    if task_name:
        # Requirement 1: Using list of dictionaries to store tasks
        tasks.append({"task": task_name, "completed": False})
        save_tasks(tasks)
        print(f"Task '{task_name}' added successfully!")
    else:
        print("Task description cannot be empty.")

def display_tasks(tasks):
    """Requirement 3: Function to display tasks."""
    if not tasks:
        print("\nYour To-Do List is empty.")
        return

    print("\n--- Current To-Do List ---")
    for index, t in enumerate(tasks, start=1):
        status_marker = "[X]" if t["completed"] else "[ ]"
        print(f"{index}. {status_marker} {t['task']}")

def delete_task(tasks):
    """Requirement 3: Function to delete tasks."""
    display_tasks(tasks)
    if not tasks:
        return

    try:
        choice = int(input("\nEnter the task number to delete: "))
        if 1 <= choice <= len(tasks):
            removed_task = tasks.pop(choice - 1)
            save_tasks(tasks)
            print(f"Deleted task: '{removed_task['task']}'")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def mark_completed(tasks):
    """Requirement 4: Function to mark tasks as completed."""
    display_tasks(tasks)
    if not tasks:
        return

    try:
        choice = int(input("\nEnter the task number to mark as completed: "))
        if 1 <= choice <= len(tasks):
            tasks[choice - 1]["completed"] = True
            save_tasks(tasks)
            print(f"Task '{tasks[choice - 1]['task']}' marked as completed!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def main():
    # Load existing tasks at the start of the program
    tasks = load_tasks()

    while True:
        print("\n===== TO-DO LIST MANAGER =====")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Mark Task as Completed")
        print("4. Delete Task")
        print("5. Exit")
        
        choice = input("Choose an option (1-5): ").strip()
        
        if choice == "1":
            display_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            mark_completed(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please select between 1 and 5.")

if __name__ == "__main__":
    main()