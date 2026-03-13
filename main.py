from fastapi import FastAPI, HTTPException
from models import Task

app = FastAPI()

tasks = []

@app.get("/")
def root():
    return {"message": "To Do List API"}

@app.post("/tasks")
def create_task(task: Task):
    tasks.append(task)
    return tasks

@app.get("/tasks", response_model=list[Task])
def list_tasks(limit: int = 10):
    return tasks[:limit]


@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id:int) -> Task:
  if task_id < len(tasks):
    return tasks[task_id]   
  else:
    raise HTTPException(status_code=404, detail=f"Task with id {task_id} not found")

@app.delete(f"/task/{task_id}")
def delete_tasks(task_id:int) -> Task:
    if(task_id < len(tasks)):
        return tasks.pop(task_id)
    else:
        raise HTTPException(status_code=404, detail=f"Task with id {task_id} not found")

@app.put(f"/task/{task_id}")
def update_task(task_id:int, task: Task) -> Task:
    if(task_id < len(tasks)):
        tasks[task_id] = task
        return tasks[task_id]
    else:
        raise HTTPException(status_code=404, detail=f"Task with id {task_id} not found")