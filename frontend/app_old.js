const tasksList = document.getElementById('tasks-list');
const newTaskInput = document.getElementById('new-task');
const addTaskBtn = document.getElementById('add-task');

addTaskBtn.addEventListener('click', () => {
    const task = newTaskInput.value.trim();
    if(task){
        const li = document.createElement('li');
        li.textContent = task;
        tasksList.appendChild(li);
        newTaskInput.value = '';
    }
});

