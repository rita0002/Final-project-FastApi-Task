from fastapi import FastAPI, HTTPException

from models import Task, TaskCreate
from helpers import load_tasks, save_tasks


app = FastAPI(title="Task Management API")   # create API app


# simple route to check if API is running
@app.get("/")
def root():
    return {"message": "FastAPI Task Manager Running"}


# get all tasks, optional filter by completed status
@app.get("/tasks")
def get_all_tasks(completed: bool | None = None):

    tasks = load_tasks()

    if completed is not None:
        tasks = [task for task in tasks if task["completed"] == completed]

    return tasks


# return task statistics
# placed before /tasks/{task_id} so it doesn't conflict with dynamic route
@app.get("/tasks/stats")
def task_statistics():

    tasks = load_tasks()

    total = len(tasks)

    # count completed tasks
    completed = sum(1 for t in tasks if t["completed"])

    pending = total - completed

    # calculate completion percentage safely
    completion_percentage = (completed / total * 100) if total else 0

    return {
        "total_tasks": total,
        "completed_tasks": completed,
        "pending_tasks": pending,
        "completion_percentage": completion_percentage
    }


# return a single task by id
@app.get("/tasks/{task_id}")
def get_task(task_id: int):

    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            return task

    raise HTTPException(status_code=404, detail="Task not found")


# create a new task
@app.post("/tasks")
def create_task(task: TaskCreate):

    tasks = load_tasks()

    new_id = 1

    if tasks:
        new_id = max(t["id"] for t in tasks) + 1   # generate next id

    new_task = {
        "id": new_id,
        "title": task.title,
        "description": task.description,
        "completed": False
    }

    tasks.append(new_task)

    save_tasks(tasks)

    return new_task


# update an existing task
@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: TaskCreate):

    tasks = load_tasks()

    for i, task in enumerate(tasks):

        if task["id"] == task_id:

            # update task fields
            tasks[i]["title"] = updated_task.title
            tasks[i]["description"] = updated_task.description

            save_tasks(tasks)

            return tasks[i]

    raise HTTPException(status_code=404, detail="Task not found")


# delete a specific task
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):

    tasks = load_tasks()

    # keep all tasks except the one to delete
    tasks = [task for task in tasks if task["id"] != task_id]

    save_tasks(tasks)

    return {"message": "Task deleted successfully"}


# remove all tasks
@app.delete("/tasks")
def delete_all_tasks():

    save_tasks([])

    return {"message": "All tasks deleted"}