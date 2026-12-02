
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from fastapi import FastAPI, Depends, HTTPException, status
from auth import router as auth_router, get_current_user
from database import get_db
from models import User, Project, Task
from schemas import (
    UserResponse,
    ProjectCreate,
    ProjectResponse,
    TaskCreate,
    TaskResponse
)
from permissions import (
    check_project_permission,
    check_task_permission
)

app = FastAPI(title="Task Manager API")

app.include_router(auth_router)


# =========================
# USERS
# =========================

@app.get("/users/me", response_model=UserResponse)
def read_current_user(
    current_user: User = Depends(get_current_user)
):
    return current_user


# =========================
# PROJECTS
# =========================

# יצירת פרויקט
@app.post("/projects", response_model=ProjectResponse)
def create_project(
    project_data: ProjectCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    new_project = Project(
        name=project_data.name,
        description=project_data.description,
        user_id=current_user.id
    )

    db.add(new_project)
    db.commit()
    db.refresh(new_project)

    return new_project


# הצגת כל הפרויקטים של המשתמש
@app.get("/projects", response_model=list[ProjectResponse])
def read_projects(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    projects = db.query(Project).filter(
        Project.user_id == current_user.id
    ).all()

    return projects


# הצגת פרויקט ספציפי
@app.get("/projects/{project_id}", response_model=ProjectResponse)
def read_project(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    project = check_project_permission(
        db, project_id, current_user
    )

    return project


# עדכון פרויקט
@app.put("/projects/{project_id}", response_model=ProjectResponse)
def update_project(
    project_id: int,
    project_data: ProjectCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    project = check_project_permission(
        db, project_id, current_user
    )

    project.name = project_data.name
    project.description = project_data.description

    db.commit()
    db.refresh(project)

    return project


# מחיקת פרויקט
@app.delete("/projects/{project_id}")
def delete_project(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    project = check_project_permission(
        db, project_id, current_user
    )

    existing_task = db.query(Task).filter(
        Task.project_id == project.id
    ).first()

    if existing_task:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Cannot delete project because it contains tasks"
        )

    db.delete(project)
    db.commit()

    return {"message": "Project deleted successfully"}
# =========================
# TASKS
# =========================

# יצירת משימה
@app.post("/tasks", response_model=TaskResponse)
def create_task(
    task_data: TaskCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    check_project_permission(
        db, task_data.project_id, current_user
    )

    new_task = Task(
        title=task_data.title,
        description=task_data.description,
        status=task_data.status,
        priority=task_data.priority,
        project_id=task_data.project_id,
        user_id=current_user.id
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task


# הצגת כל המשימות של המשתמש
@app.get("/tasks", response_model=list[TaskResponse])
def read_tasks(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    tasks = db.query(Task).filter(
        Task.user_id == current_user.id
    ).all()

    return tasks


# הצגת משימה ספציפית
@app.get("/tasks/{task_id}", response_model=TaskResponse)
def read_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    task = check_task_permission(
        db, task_id, current_user
    )

    return task


# עדכון משימה
@app.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(
    task_id: int,
    task_data: TaskCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    task = check_task_permission(
        db, task_id, current_user
    )

    check_project_permission(
        db, task_data.project_id, current_user
    )

    task.title = task_data.title
    task.description = task_data.description
    task.status = task_data.status
    task.priority = task_data.priority
    task.project_id = task_data.project_id

    db.commit()
    db.refresh(task)

    return task


# מחיקת משימה
@app.delete("/tasks/{task_id}")
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    task = check_task_permission(
        db, task_id, current_user
    )

    db.delete(task)
    db.commit()

    return {"message": "Task deleted successfully"}
