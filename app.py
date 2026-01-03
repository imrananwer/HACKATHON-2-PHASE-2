from flask import Flask, jsonify, request
from flask_cors import CORS
import json
import os

app = Flask(__name__)
CORS(app)

DB_FILE = "database.json"

def read_db():
    if not os.path.exists(DB_FILE):
        return []
    with open(DB_FILE, "r") as f:
        return json.load(f)

def write_db(data):
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=4)

@app.route("/todos", methods=["GET"])
def get_todos():
    return jsonify(read_db())

@app.route("/todos", methods=["POST"])
def add_todo():
    todos = read_db()
    todo = request.get_json()
    todos.append(todo)
    write_db(todos)
    return jsonify(todo), 201

@app.route("/todos/<int:id>", methods=["PUT"])
def update_todo(id):
    todos = read_db()
    for todo in todos:
        if todo["id"] == id:
            todo["completed"] = not todo.get("completed", False)
            write_db(todos)
            return jsonify(todo)
    return jsonify({"error": "Todo not found"}), 404

@app.route("/todos/<int:id>", methods=["DELETE"])
def delete_todo(id):
    todos = read_db()
    todos = [t for t in todos if t["id"] != id]
    write_db(todos)
    return jsonify({"result": "success"})

if __name__ == "__main__":
    app.run(debug=True)

