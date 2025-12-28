import tkinter as tk
from tkinter import messagebox, ttk
import json
from datetime import datetime
import os

# ------------------ Global Data ------------------
TASK_FILE = "tasks.json"
tasks = []
task_cards = []

# ------------------ Save / Load ------------------
def save_tasks():
    data = []
    for t in tasks:
        data.append({
            "task": t['task'],
            "due": t['due'],
            "priority": t['priority'],
            "completed": t['completed']
        })
    with open(TASK_FILE, "w") as f:
        json.dump(data, f, indent=4)

def load_tasks():
    if os.path.exists(TASK_FILE):
        with open(TASK_FILE, "r") as f:
            data = json.load(f)
        for t in data:
            create_task_card(t['task'], t['due'], t['priority'], t['completed'])

# ------------------ Add / Delete / Clear ------------------
def add_task():
    task_text = task_entry.get()
    due_date = due_entry.get()
    priority = priority_var.get()
    
    if not task_text:
        messagebox.showwarning("Warning", "Please enter a task!")
        return
    
    if due_date:
        try:
            datetime.strptime(due_date, "%Y-%m-%d")
        except ValueError:
            messagebox.showwarning("Warning", "Due date must be YYYY-MM-DD!")
            return
    
    create_task_card(task_text, due_date, priority)
    task_entry.delete(0, tk.END)
    due_entry.delete(0, tk.END)
    priority_var.set("Medium")
    save_tasks()

def delete_task(card_frame, task_dict):
    card_frame.destroy()
    tasks.remove(task_dict)
    task_cards.remove(card_frame)
    save_tasks()

def clear_tasks():
    for card in task_cards:
        card.destroy()
    tasks.clear()
    task_cards.clear()
    save_tasks()

# ------------------ Edit Task ------------------
def edit_task(task_dict, card_frame):
    def save_edit():
        new_task = edit_task_entry.get()
        new_due = edit_due_entry.get()
        new_priority = edit_priority_var.get()
        
        if not new_task:
            messagebox.showwarning("Warning", "Task cannot be empty!")
            return
        if new_due:
            try:
                datetime.strptime(new_due, "%Y-%m-%d")
            except ValueError:
                messagebox.showwarning("Warning", "Due date must be YYYY-MM-DD!")
                return
        
        task_dict['task'] = new_task
        task_dict['due'] = new_due
        task_dict['priority'] = new_priority
        
        card_frame.destroy()
        task_cards.remove(card_frame)
        create_task_card(new_task, new_due, new_priority, task_dict.get('completed', False))
        edit_window.destroy()
        save_tasks()
    
    edit_window = tk.Toplevel(root)
    edit_window.title("Edit Task")
    edit_window.configure(bg="#1F2937")
    
    tk.Label(edit_window, text="Task:", bg="#1F2937", fg="#F9FAFB").pack(pady=5)
    edit_task_entry = tk.Entry(edit_window, width=30, bg="#374151", fg="#F9FAFB", insertbackground="#F9FAFB")
    edit_task_entry.pack(pady=5)
    edit_task_entry.insert(0, task_dict['task'])
    
    tk.Label(edit_window, text="Due Date (YYYY-MM-DD):", bg="#1F2937", fg="#F9FAFB").pack(pady=5)
    edit_due_entry = tk.Entry(edit_window, width=30, bg="#374151", fg="#F9FAFB", insertbackground="#F9FAFB")
    edit_due_entry.pack(pady=5)
    edit_due_entry.insert(0, task_dict['due'])
    
    tk.Label(edit_window, text="Priority:", bg="#1F2937", fg="#F9FAFB").pack(pady=5)
    edit_priority_var = tk.StringVar(value=task_dict['priority'])
    edit_priority_combo = ttk.Combobox(edit_window, textvariable=edit_priority_var, values=["High","Medium","Low"], state="readonly", width=28)
    edit_priority_combo.pack(pady=5)
    
    tk.Button(edit_window, text="Save", bg="#3B82F6", fg="white", command=save_edit).pack(pady=10)

# ------------------ Sorting ------------------
def sort_by_priority():
    priority_order = {"High": 1, "Medium": 2, "Low": 3}
    tasks.sort(key=lambda x: priority_order.get(x['priority'], 2))
    refresh_task_cards()

def sort_by_due_date():
    def parse_date(d):
        try:
            return datetime.strptime(d, "%Y-%m-%d")
        except:
            return datetime.max
    tasks.sort(key=lambda x: parse_date(x['due']))
    refresh_task_cards()

def refresh_task_cards():
    for card in task_cards:
        card.destroy()
    task_cards.clear()
    for t in tasks:
        create_task_card(t['task'], t['due'], t['priority'], t['completed'])

# ------------------ Drag & Drop ------------------
drag_data = {"widget": None, "y": 0}

def on_start_drag(event, card):
    drag_data["widget"] = card
    drag_data["y"] = event.y_root

def on_drag_motion(event, card):
    dy = event.y_root - drag_data["y"]
    index = task_cards.index(card)
    if dy < -20 and index > 0:  # move up
        task_cards[index], task_cards[index-1] = task_cards[index-1], task_cards[index]
        tasks[index], tasks[index-1] = tasks[index-1], tasks[index]
        refresh_task_cards()
        drag_data["y"] = event.y_root
    elif dy > 20 and index < len(task_cards)-1:  # move down
        task_cards[index], task_cards[index+1] = task_cards[index+1], task_cards[index]
        tasks[index], tasks[index+1] = tasks[index+1], tasks[index]
        refresh_task_cards()
        drag_data["y"] = event.y_root
    save_tasks()

def on_drop(event, card):
    drag_data["widget"] = None
    drag_data["y"] = 0

# ------------------ UI Setup ------------------
root = tk.Tk()
root.title("Ultimate Todo List")
root.geometry("520x700")
root.configure(bg="#1F2937")

title_font = ("Helvetica", 20, "bold")
task_font = ("Helvetica", 12)

title_label = tk.Label(root, text="My Todo List", bg="#1F2937", fg="#F9FAFB", font=title_font)
title_label.pack(pady=15)

task_entry = tk.Entry(root, width=30, bg="#374151", fg="#F9FAFB", insertbackground="#F9FAFB")
task_entry.pack(pady=5, ipady=5)

due_entry = tk.Entry(root, width=30, bg="#374151", fg="#F9FAFB", insertbackground="#F9FAFB")
due_entry.pack(pady=5)
due_entry.insert(0, "YYYY-MM-DD")

priority_var = tk.StringVar(value="Medium")
priority_combo = ttk.Combobox(root, textvariable=priority_var, values=["High","Medium","Low"], state="readonly", width=28)
priority_combo.pack(pady=5)

button_frame = tk.Frame(root, bg="#1F2937")
button_frame.pack(pady=10)

add_button = tk.Button(button_frame, text="Add Task", bg="#3B82F6", fg="white", width=12, bd=0, relief="raised", command=add_task)
add_button.grid(row=0, column=0, padx=5)

clear_button = tk.Button(root, text="Clear All", bg="#10B981", fg="white", width=30, bd=0, relief="raised", command=clear_tasks)
clear_button.pack(pady=10)

# ----- Sort Buttons -----
sort_frame = tk.Frame(root, bg="#1F2937")
sort_frame.pack(pady=5)

sort_priority_btn = tk.Button(sort_frame, text="Sort by Priority", bg="#F59E0B", fg="white", width=15, bd=0, command=sort_by_priority)
sort_priority_btn.grid(row=0, column=0, padx=5)

sort_due_btn = tk.Button(sort_frame, text="Sort by Due Date", bg="#3B82F6", fg="white", width=15, bd=0, command=sort_by_due_date)
sort_due_btn.grid(row=0, column=1, padx=5)

# ----- Scrollable frame -----
tasks_frame = tk.Frame(root, bg="#1F2937")
tasks_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

canvas = tk.Canvas(tasks_frame, bg="#1F2937", highlightthickness=0)
scrollbar = tk.Scrollbar(tasks_frame, orient="vertical", command=canvas.yview)
scrollable_frame = tk.Frame(canvas, bg="#1F2937")

scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# ------------------ Task Card ------------------
def create_task_card(task_text, due_date, priority, completed=False):
    card_frame = tk.Frame(scrollable_frame, bg="#374151", bd=0, relief="ridge")
    card_frame.pack(fill="x", pady=5, padx=5)

    color_map = {"High":"#EF4444", "Medium":"#FBBF24", "Low":"#10B981"}
    priority_color = color_map.get(priority, "#FBBF24")
    
    task_label = tk.Label(card_frame, text=f"{task_text} | Due: {due_date if due_date else 'N/A'} | Priority: {priority}",
                          bg="#374151", fg=priority_color, font=task_font, anchor="w")
    task_label.pack(side="left", padx=10, pady=8, fill="x", expand=True)

    btn_frame = tk.Frame(card_frame, bg="#374151")
    btn_frame.pack(side="right", padx=5)

    task_dict = {'task':task_text, 'due':due_date, 'priority':priority, 'completed':completed}

    # Complete button
    def toggle_complete():
        completed_status = not task_dict['completed']
        task_dict['completed'] = completed_status
        task_label.config(fg="#9CA3AF" if completed_status else priority_color)
        save_tasks()
    complete_btn = tk.Button(btn_frame, text="✔", bg="#3B82F6", fg="white", width=3, bd=0, command=toggle_complete)
    complete_btn.pack(side="left", padx=2)

    # Edit button
    edit_btn = tk.Button(btn_frame, text="Edit", bg="#F59E0B", fg="white", width=5, bd=0, command=lambda: edit_task(task_dict, card_frame))
    edit_btn.pack(side="left", padx=2)

    # Delete button
    delete_btn = tk.Button(btn_frame, text="Delete", bg="#EF4444", fg="white", width=5, bd=0,
                           command=lambda: delete_task(card_frame, task_dict))
    delete_btn.pack(side="left", padx=2)

    # Bind drag events
    card_frame.bind("<Button-1>", lambda e: on_start_drag(e, card_frame))
    card_frame.bind("<B1-Motion>", lambda e: on_drag_motion(e, card_frame))
    card_frame.bind("<ButtonRelease-1>", lambda e: on_drop(e, card_frame))

    tasks.append(task_dict)
    task_cards.append(card_frame)

# Load saved tasks
load_tasks()

root.mainloop()

