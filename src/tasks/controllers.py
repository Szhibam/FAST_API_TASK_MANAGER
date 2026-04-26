from src.tasks.dtos import TaskSchema
from sqlalchemy.orm import Session
from src.tasks.models import TaskModel
from fastapi import HTTPException, status


def create_tasks(body: TaskSchema, db: Session):
    data = body.model_dump()
    data = TaskModel(
        title=body.title,
        description=body.description,
        is_completed=body.is_completed
    )
    db.add(data)
    db.commit()
    db.refresh(data)
    return data

def get_tasks(db: Session):
    tasks =  db.query(TaskModel).all()
    # return {"Status": "All Tasks ", "Data": tasks} 
    return tasks


def get_one_task(task_id: int, db: Session):
    task = db.query(TaskModel).get(task_id)
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Task with id {task_id} not found")
    # return {"Status": "Task Found", "Data": task}
    return task


def update_task(body:TaskSchema, task_id:int, db:Session):
    task = db.query(TaskModel).get(task_id)
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Task with id {task_id} not found")
    body_data = body.model_dump()
    for key, value in body_data.items():
        setattr(task, key, value)
    db.add(task)
    db.commit()
    db.refresh(task)
    # return {"Status": "Task Updated", "Data": task}
    return task

def delete_task(task_id: int, db: Session):
    task = db.query(TaskModel).get(task_id)
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Task with id {task_id} not found")
    db.delete(task)
    db.commit()
    # return {"Status": "Task Deleted"}
    return None