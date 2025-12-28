from flask import Flask, request, jsonify, send_file
import json

app = Flask(__name__)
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

@app.route("/")
def home():
    return send_file("index.html")

@app.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify(load_tasks())

@app.route("/add", methods=["POST"])
def add_task():
    data = request.json
    tasks = load_tasks()

    task = {
        "task": data["task"],
        "due": data.get("due", ""),
        "priority": data.get("priority", "Low"),
        "completed": False
    }

    tasks.append(task)
    save_tasks(tasks)
    return jsonify(task)

@app.route("/complete/<int:index>", methods=["POST"])
def complete_task(index):
    tasks = load_tasks()
    if index < len(tasks):
        tasks[index]["completed"] = True
        save_tasks(tasks)
    return jsonify({"success": True})

@app.route("/delete/<int:index>", methods=["POST"])
def delete_task(index):
    tasks = load_tasks()
    if index < len(tasks):
        tasks.pop(index)
        save_tasks(tasks)
    return jsonify({"success": True})

if __name__ == "__main__":
    app.run(debug=True)

