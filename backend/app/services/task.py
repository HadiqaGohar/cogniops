from sqlalchemy.orm import Session
from ..models import Task, TaskStatus
from ..schemas import TaskCreate, TaskUpdate
from fastapi import HTTPException


def create_task_service(task: TaskCreate, user_id: int, db: Session) -> Task:
    db_task = Task(
        user_id=user_id,
        title=task.title,
        description=task.description,
        priority=task.priority,
        due_date=task.due_date,
        status=TaskStatus.TODO
    )
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task


def list_tasks_service(user_id: int, db: Session) -> list:
    tasks = db.query(Task).filter(Task.user_id == user_id).order_by(Task.priority.desc(), Task.created_at.desc()).all()
    return tasks


def update_task_service(task_id: int, task: TaskUpdate, user_id: int, db: Session) -> Task:
    db_task = db.query(Task).filter(Task.id == task_id, Task.user_id == user_id).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")

    if task.title is not None:
        db_task.title = task.title
    if task.description is not None:
        db_task.description = task.description
    if task.status is not None:
        db_task.status = task.status
    if task.priority is not None:
        db_task.priority = task.priority
    if task.due_date is not None:
        db_task.due_date = task.due_date

    db.commit()
    db.refresh(db_task)
    return db_task


def delete_task_service(task_id: int, user_id: int, db: Session) -> dict:
    db_task = db.query(Task).filter(Task.id == task_id, Task.user_id == user_id).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")

    db.delete(db_task)
    db.commit()
    return {"message": "Task deleted successfully"}