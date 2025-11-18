from sqlalchemy.orm import Session
from . import models, schemas
from uuid import UUID

def create_task(db: Session, data: schemas.TaskCreate):
    obj = models.Task(title=data.title, description=data.description, status=data.status)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def get_task(db: Session, task_id: UUID):
    return db.query(models.Task).filter(models.Task.id==task_id).first()

def get_tasks(db: Session, skip=0, limit=10):
    return db.query(models.Task).order_by(models.Task.created_at.desc()).offset(skip).limit(limit).all()

def update_task(db: Session, task, data: schemas.TaskUpdate):
    if data.title: task.title = data.title
    if data.status: task.status = data.status
    db.commit()
    db.refresh(task)
    return task

def delete_task(db: Session, task):
    db.delete(task)
    db.commit()
