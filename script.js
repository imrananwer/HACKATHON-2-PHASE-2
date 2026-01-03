const API_URL = "http://127.0.0.1:5000/api/tasks";

const titleInput = document.getElementById("title");
const descInput = document.getElementById("description");
const addBtn = document.getElementById("addTask");
const taskList = document.getElementById("taskList");

async function fetchTasks() {
    const res = await fetch(API_URL);
    const tasks = await res.json();
    renderTasks(tasks);
}

function renderTasks(tasks) {
    taskList.innerHTML = "";

    tasks.forEach((task, index) => {
        const li = document.createElement("li");

        li.innerHTML = `
            <span style="text-decoration:${task.completed ? 'line-through' : 'none'}">
                ${task.title}
            </span>
            <button onclick="toggleTask(${index})">✔</button>
            <button onclick="deleteTask(${index})">❌</button>
        `;

        taskList.appendChild(li);
    });
}

addBtn.addEventListener("click", async () => {
    const title = titleInput.value.trim();
    if (!title) return;

    await fetch(API_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ title })
    });

    titleInput.value = "";
    fetchTasks();
});

async function toggleTask(index) {
    await fetch(`${API_URL}/${index}`, { method: "PUT" });
    fetchTasks();
}

async function deleteTask(index) {
    await fetch(`${API_URL}/${index}`, { method: "DELETE" });
    fetchTasks();
}

// page load
fetchTasks();

