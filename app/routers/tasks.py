from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from uuid import UUID
from .. import crud, schemas, deps, exceptions

router = APIRouter(prefix="/tasks")

@router.post("/", response_model=schemas.TaskOut)
def create(data: schemas.TaskCreate, db: Session = Depends(deps.get_db)):
    return crud.create_task(db, data)

@router.get("/", response_model=list[schemas.TaskOut])
def list(page:int=1, page_size:int=10, db: Session=Depends(deps.get_db)):
    skip = (page-1)*page_size
    return crud.get_tasks(db, skip, page_size)

@router.get("/{task_id}", response_model=schemas.TaskOut)
def get(task_id: UUID, db: Session=Depends(deps.get_db)):
    obj = crud.get_task(db, task_id)
    if not obj: exceptions.not_found("Task")
    return obj

@router.put("/{task_id}", response_model=schemas.TaskOut)
def update(task_id:UUID, data:schemas.TaskUpdate, db:Session=Depends(deps.get_db)):
    obj = crud.get_task(db, task_id)
    if not obj: exceptions.not_found("Task")
    return crud.update_task(db, obj, data)

@router.delete("/{task_id}")
def delete(task_id:UUID, db:Session=Depends(deps.get_db)):
    obj = crud.get_task(db, task_id)
    if not obj: exceptions.not_found("Task")
    crud.delete_task(db, obj)
    return {"deleted": True}
