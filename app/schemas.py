from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime
import enum

class TaskStatus(str, enum.Enum):
    pending = "pending"
    in_progress = "in_progress"
    completed = "completed"

class TaskPriority(str, enum.Enum):
    low = "low"
    medium = "medium"
    high = "high"

class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str
    role_id: Optional[str] = None

class UserRead(UserBase):
    id: str
    role_id: str
    created_at: datetime

    class Config:
        from_attributes = True


class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    status: TaskStatus = TaskStatus.pending
    priority: TaskPriority = TaskPriority.medium

class TaskCreate(TaskBase):
    pass

class TaskUpdate(TaskBase):
    pass

class TaskRead(TaskBase):
    id: str
    owner_id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True




# # User Schema




# from pydantic import BaseModel, EmailStr
# from typing import Optional
# from datetime import datetime
# import enum

# # User Base Schema

# class UserCreate(BaseModel):
#     email: EmailStr
#     password: str
#     role_id: str

# # User Response Schema

# class UserResponse(BaseModel):
#     id: str
#     email: EmailStr
#     role_id: str
#     created_at: datetime

#     class Config:
#         orm_mode = True

# # Task Schema

# class TaskCreate(BaseModel):
#     title: str
#     description: Optional[str] = None
#     priority: str


# class TaskUpdate(BaseModel):
#     title: Optional[str]
#     description: Optional[str]
#     status: Optional[str]
#     priority: Optional[str]


# class TaskResponse(BaseModel):
#     id: str
#     title: str
#     status: str
#     priority: str

#     class Config:
#         orm_mode = True


