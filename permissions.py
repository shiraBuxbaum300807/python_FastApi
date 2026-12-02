from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from models import Project, Task, User


def check_project_permission(
    db: Session,
    project_id: int,
    current_user: User
):
    project = db.query(Project).filter(
        Project.id == project_id,
        Project.user_id == current_user.id
    ).first()

    if project is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )

    return project


def check_task_permission(
    db: Session,
    task_id: int,
    current_user: User
):
    task = db.query(Task).filter(
        Task.id == task_id,
        Task.user_id == current_user.id
    ).first()

    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    return task