const todoInput = document.getElementById('todo-input');
const addBtn = document.getElementById('add-btn');
const todoList = document.getElementById('todo-list');
const filters = document.querySelectorAll('.filter-btn');

let todos = [];

// Add todo
function addTodo() {
  const text = todoInput.value.trim();
  if (text === '') return;

  const todo = {
    text,
    completed: false,
    id: Date.now()
  };
  todos.push(todo);
  todoInput.value = '';
  renderTodos();
}

// Render todos
function renderTodos(filter = 'all') {
  todoList.innerHTML = '';

  let filtered = todos;
  if (filter === 'completed') filtered = todos.filter(t => t.completed);
  if (filter === 'pending') filtered = todos.filter(t => !t.completed);

  filtered.forEach(todo => {
    const li = document.createElement('li');
    li.className = todo.completed ? 'completed' : '';
    li.innerHTML = `
      <span>${todo.text}</span>
      <button class="delete-btn" data-id="${todo.id}">Delete</button>
    `;
    li.querySelector('span').addEventListener('click', () => toggleComplete(todo.id));
    li.querySelector('.delete-btn').addEventListener('click', () => deleteTodo(todo.id));
    todoList.appendChild(li);
  });
}

// Toggle complete
function toggleComplete(id) {
  todos = todos.map(t => t.id === id ? {...t, completed: !t.completed} : t);
  renderTodos();
}

// Delete todo
function deleteTodo(id) {
  todos = todos.filter(t => t.id !== id);
  renderTodos();
}

// Filter buttons
filters.forEach(btn => {
  btn.addEventListener('click', () => {
    renderTodos(btn.dataset.filter);
  });
});

// Add button click
addBtn.addEventListener('click', addTodo);

// Keyboard shortcut: Enter only
todoInput.addEventListener('keypress', (e) => {
  if (e.key === 'Enter') {
    addTodo();
  }
});

// Initial render
renderTodos();

