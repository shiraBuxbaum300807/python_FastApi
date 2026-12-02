
from pydantic import BaseModel, EmailStr, ConfigDict
from enums import TaskStatus, TaskPriority

# קבלת נתונים בהרשמה
class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str


# קבלת נתונים בהתחברות
class UserLogin(BaseModel):
    email: EmailStr
    password: str


# החזרת פרטי משתמש
class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr

    model_config = ConfigDict(from_attributes=True)


# קבלת נתונים ליצירת פרויקט
class ProjectCreate(BaseModel):
    name: str
    description: str | None = None


# החזרת פרטי פרויקט
class ProjectResponse(BaseModel):
    id: int
    name: str
    description: str | None = None

    model_config = ConfigDict(from_attributes=True)


# קבלת נתונים ליצירת משימה
class TaskCreate(BaseModel):
    title: str
    description: str | None = None
    status:TaskStatus = TaskStatus.PENDING
    priority: TaskPriority = TaskPriority.MEDIUM
    project_id: int


# החזרת פרטי משימה
class TaskResponse(BaseModel):
    id: int
    title: str
    description: str | None = None
    status:TaskStatus
    priority:TaskPriority
    project_id: int

    model_config = ConfigDict(from_attributes=True)
