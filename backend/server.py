from flask import Flask, jsonify, request
import json
import os

app = Flask(__name__)
DB_FILE = 'backend/database.json'

def load_tasks():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, 'r') as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(DB_FILE, 'w') as f:
        json.dump(tasks, f)

@app.route('/tasks', methods=['GET'])
def get_tasks():
    return jsonify(load_tasks())

@app.route('/tasks', methods=['POST'])
def add_task():
    tasks = load_tasks()
    task = request.json.get('task')
    if task:
        tasks.append({"task": task, "completed": False})
        save_tasks(tasks)
        return jsonify({"status": "success"}), 201
    return jsonify({"status": "error", "message": "Task required"}), 400

if __name__ == '__main__':
    app.run(debug=True)

