"""Database operations, kept out of the route files.

Routes handle HTTP. This handles data. Keeping them apart means the same
operation can be reused and tested without going through the web layer.
"""

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.task import Task, User
from app.schemas.task import TaskCreate, TaskUpdate, UserCreate
from app.core.security import hash_password


# ---------- tasks ----------

def get_tasks(db: Session, owner_id: int) -> list[Task]:
    stmt = select(Task).where(Task.owner_id == owner_id).order_by(Task.id)
    return list(db.scalars(stmt).all())


def get_task(db: Session, task_id: int, owner_id: int) -> Task | None:
    stmt = select(Task).where(Task.id == task_id, Task.owner_id == owner_id)
    return db.scalars(stmt).first()


def create_task(db: Session, data: TaskCreate, owner_id: int) -> Task:
    task = Task(**data.model_dump(), owner_id=owner_id)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def update_task(db: Session, task: Task, data: TaskUpdate) -> Task:
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(task, field, value)
    db.commit()
    db.refresh(task)
    return task


def delete_task(db: Session, task: Task) -> None:
    db.delete(task)
    db.commit()


# ---------- users ----------

def get_user_by_email(db: Session, email: str) -> User | None:
    return db.scalars(select(User).where(User.email == email)).first()


def create_user(db: Session, data: UserCreate) -> User:
    user = User(email=data.email, hashed_password=hash_password(data.password))
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
