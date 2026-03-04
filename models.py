from pydantic import BaseModel


# model representing a stored task
class Task(BaseModel):
    id: int
    title: str
    description: str | None = None
    completed: bool = False


# model used when creating a new task (id will be generated)
class TaskCreate(BaseModel):
    title: str
    description: str | None = None