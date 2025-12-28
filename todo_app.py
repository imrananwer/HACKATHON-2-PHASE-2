import json

TASK_FILE = "tasks.json"

def load_tasks():
    try:
        with open(TASK_FILE, "r") as f:
            return json.load(f)
    except:
        return []

def save_tasks(tasks):
    with open(TASK_FILE, "w") as f:
        json.dump(tasks, f, indent=4)

def add_task(title, description):
    tasks = load_tasks()
    task = {"id": len(tasks)+1, "title": title, "description": description, "completed": False}
    tasks.append(task)
    save_tasks(tasks)

def delete_task(task_id):
    tasks = load_tasks()
    tasks = [t for t in tasks if t["id"] != task_id]
    save_tasks(tasks)

def complete_task(task_id):
    tasks = load_tasks()
    for t in tasks:
        if t["id"] == task_id:
            t["completed"] = True
    save_tasks(tasks)

if __name__ == "__main__":
    while True:
        print("1. Add Task\n2. Delete Task\n3. Complete Task\n4. Show Tasks\n5. Exit")
        choice = input("Choice: ")
        if choice == "1":
            t = input("Title: ")
            d = input("Description: ")
            add_task(t, d)
        elif choice == "2":
            tid = int(input("Task ID to delete: "))
            delete_task(tid)
        elif choice == "3":
            tid = int(input("Task ID to complete: "))
            complete_task(tid)
        elif choice == "4":
            for task in load_tasks():
                print(task)
        elif choice == "5":
            break

