from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from uuid import UUID, uuid4
from typing import List
from enum import Enum
import uvicorn

app = FastAPI()

class TaskStatus(str, Enum):
    CREATED = "created"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"

class TaskCreate(BaseModel):
    title: str
    description: str | None = None
    status: TaskStatus = TaskStatus.CREATED

class Task(TaskCreate):
    id: UUID

# In-memory storage for simplicity
tasks_db: List[Task] = []

@app.post("/tasks/", response_model=Task)
async def create_task(task: TaskCreate):
    task_dict = task.dict()
    task_dict["id"] = uuid4()
    new_task = Task(**task_dict)
    tasks_db.append(new_task)
    return new_task

@app.get("/tasks/{task_id}", response_model=Task)
async def get_task(task_id: UUID):
    for task in tasks_db:
        if task.id == task_id:
            return task
    raise HTTPException(status_code=404, detail="Task not found")

@app.get("/tasks/", response_model=List[Task])
async def get_tasks():
    return tasks_db

@app.put("/tasks/{task_id}", response_model=Task)
async def update_task(task_id: UUID, task_update: TaskCreate):
    for task in tasks_db:
        if task.id == task_id:
            task.title = task_update.title
            task.description = task_update.description
            task.status = task_update.status
            return task
    raise HTTPException(status_code=404, detail="Task not found")

@app.delete("/tasks/{task_id}")
async def delete_task(task_id: UUID):
    for i, task in enumerate(tasks_db):
        if task.id == task_id:
            tasks_db.pop(i)
            return {"message": "Task deleted"}
    raise HTTPException(status_code=404, detail="Task not found")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)