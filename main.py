import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

# ------------------ Data Persistence ------------------
DATA_FILE = "tasks.json"

def load_tasks():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

def save_tasks():
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=4)

# ------------------ App Setup ------------------
root = tk.Tk()
root.title("Ultimate Todo List")
root.geometry("650x700")
root.configure(bg="#1F2937")

tasks = load_tasks()
task_cards = []

title_font = ("Arial", 22, "bold")
task_font = ("Arial", 11)

# ------------------ UI Header ------------------
tk.Label(
    root, text="My Todo List",
    font=title_font,
    bg="#1F2937", fg="white"
).pack(pady=20)

# ------------------ Input Fields ------------------
task_entry = tk.Entry(root, width=40, font=("Arial", 11))
task_entry.pack(pady=5)

date_entry = tk.Entry(root, width=40, font=("Arial", 11))
date_entry.insert(0, "YYYY-MM-DD")
date_entry.pack(pady=5)

priority_var = tk.StringVar(value="Medium")
priority_menu = ttk.Combobox(
    root, textvariable=priority_var,
    values=["High", "Medium", "Low"],
    width=37, state="readonly"
)
priority_menu.pack(pady=5)

# ------------------ Scroll Area ------------------
canvas = tk.Canvas(root, bg="#1F2937", highlightthickness=0)
scrollbar = ttk.Scrollbar(root, orient="vertical", command=canvas.yview)
scrollable_frame = tk.Frame(canvas, bg="#1F2937")

scrollable_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
)

canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True, padx=10)
scrollbar.pack(side="right", fill="y")

# ------------------ Functions ------------------
def refresh_task_cards():
    for card in task_cards:
        card.destroy()
    task_cards.clear()

    for task in tasks:
        create_task_card(
            task["task"],
            task["due"],
            task["priority"],
            task["completed"]
        )

def add_task():
    text = task_entry.get().strip()
    due = date_entry.get().strip()
    priority = priority_var.get()

    if not text:
        messagebox.showwarning("Error", "Task cannot be empty")
        return

    tasks.append({
        "task": text,
        "due": due,
        "priority": priority,
        "completed": False
    })

    save_tasks()
    refresh_task_cards()
    task_entry.delete(0, tk.END)

def delete_task(card, task_dict):
    tasks.remove(task_dict)
    save_tasks()
    refresh_task_cards()

def clear_all():
    tasks.clear()
    save_tasks()
    refresh_task_cards()

def toggle_complete(task_dict, label):
    task_dict["completed"] = not task_dict["completed"]
    label.config(
        fg="#9CA3AF" if task_dict["completed"] else "#10B981"
    )
    save_tasks()

def sort_by_priority():
    order = {"High": 1, "Medium": 2, "Low": 3}
    tasks.sort(key=lambda x: order[x["priority"]])
    refresh_task_cards()

def sort_by_date():
    tasks.sort(key=lambda x: x["due"])
    refresh_task_cards()

# ------------------ Task Card ------------------
def create_task_card(task_text, due_date, priority, completed):
    card = tk.Frame(scrollable_frame, bg="#374151")
    card.pack(fill="x", pady=5, padx=5)

    color_map = {"High": "#EF4444", "Medium": "#FBBF24", "Low": "#10B981"}
    text_color = "#9CA3AF" if completed else color_map[priority]

    label = tk.Label(
        card,
        text=f"{task_text} | Due: {due_date} | Priority: {priority}",
        bg="#374151", fg=text_color,
        font=task_font, anchor="w"
    )
    label.pack(side="left", padx=10, pady=8, fill="x", expand=True)

    btn_frame = tk.Frame(card, bg="#374151")
    btn_frame.pack(side="right", padx=10)

    task_dict = next(
        t for t in tasks
        if t["task"] == task_text and t["due"] == due_date
    )

    tk.Button(
        btn_frame, text="✔",
        bg="#3B82F6", fg="white",
        width=3, bd=0,
        command=lambda: toggle_complete(task_dict, label)
    ).pack(side="left", padx=3)

    tk.Button(
        btn_frame, text="Delete",
        bg="#EF4444", fg="white",
        width=6, bd=0,
        command=lambda: delete_task(card, task_dict)
    ).pack(side="left", padx=3)

    task_cards.append(card)

# ------------------ Buttons ------------------
tk.Button(
    root, text="Add Task",
    bg="#3B82F6", fg="white",
    width=15, bd=0,
    command=add_task
).pack(pady=10)

tk.Button(
    root, text="Clear All",
    bg="#10B981", fg="white",
    width=40, bd=0,
    command=clear_all
).pack(pady=5)

btn_row = tk.Frame(root, bg="#1F2937")
btn_row.pack(pady=10)

tk.Button(
    btn_row, text="Sort by Priority",
    bg="#F59E0B", fg="white",
    width=18, bd=0,
    command=sort_by_priority
).pack(side="left", padx=5)

tk.Button(
    btn_row, text="Sort by Due Date",
    bg="#3B82F6", fg="white",
    width=18, bd=0,
    command=sort_by_date
).pack(side="left", padx=5)

# ------------------ Load Existing Tasks ------------------
refresh_task_cards()

root.mainloop()

