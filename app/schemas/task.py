"""Request and response shapes.

These are NOT the database tables. They describe what comes in over HTTP and
what goes back out. Keeping them separate is what stops a password hash being
returned to a client by accident.
"""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


# ---------- tasks ----------

class TaskBase(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    priority: str = Field(default="medium", pattern="^(low|medium|high)$")


class TaskCreate(TaskBase):
    pass


class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    priority: str | None = Field(default=None, pattern="^(low|medium|high)$")
    done: bool | None = None


class TaskOut(TaskBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    done: bool
    created_at: datetime


# ---------- users and auth ----------

class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: EmailStr
    # note: hashed_password is deliberately absent


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
