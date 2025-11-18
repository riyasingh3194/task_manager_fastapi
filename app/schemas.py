from pydantic import BaseModel, constr
from typing import Optional
from datetime import datetime
import uuid
from enum import Enum

class StatusEnum(str, Enum):
    pending="pending"
    in_progress="in-progress"
    completed="completed"

class TaskCreate(BaseModel):
    title: constr(min_length=1, max_length=255)
    description: Optional[str]
    status: Optional[StatusEnum] = StatusEnum.pending

class TaskUpdate(BaseModel):
    title: Optional[constr(min_length=1, max_length=255)]
    status: Optional[StatusEnum]

class TaskOut(BaseModel):
    id: uuid.UUID
    title: str
    description: Optional[str]
    status: StatusEnum
    created_at: datetime
    updated_at: datetime
    class Config:
        orm_mode = True
