import json
import os

FILE_NAME = "tasks.json"

# Load tasks from file
def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    return []

# Save tasks to file
def save_tasks(tasks):
    with open(FILE_NAME, "w") as f:
        json.dump(tasks, f, indent=4)

# Show tasks
def show_tasks(tasks):
    if not tasks:
        print("\n✅ No tasks in your list!\n")
    else:
        print("\n📝 Your To-Do List:")
        for i, task in enumerate(tasks, start=1):
            status = "✔️" if task["done"] else "❌"
            print(f"{i}. {task['title']} [{status}]")
        print()

# Main program
def main():
    tasks = load_tasks()

    while True:
        print("----- TO-DO LIST -----")
        print("1. View tasks")
        print("2. Add task")
        print("3. Mark task as done")
        print("4. Delete task")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        if choice == "1":
            show_tasks(tasks)

        elif choice == "2":
            title = input("Enter task: ")
            tasks.append({"title": title, "done": False})
            save_tasks(tasks)
            print("✅ Task added!\n")

        elif choice == "3":
            show_tasks(tasks)
            try:
                task_no = int(input("Enter task number to mark done: ")) - 1
                tasks[task_no]["done"] = True
                save_tasks(tasks)
                print("✅ Task marked as done!\n")
            except:
                print("❌ Invalid task number!\n")

        elif choice == "4":
            show_tasks(tasks)
            try:
                task_no = int(input("Enter task number to delete: ")) - 1
                tasks.pop(task_no)
                save_tasks(tasks)
                print("🗑️ Task deleted!\n")
            except:
                print("❌ Invalid task number!\n")

        elif choice == "5":
            print("👋 Goodbye! Your tasks are saved.")
            break

        else:
            print("❌ Invalid choice! Please enter 1-5.\n")

if __name__ == "__main__":
    main()
