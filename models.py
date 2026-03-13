from pydantic import BaseModel

class Task(BaseModel):
    taskText: str = None
    is_done: bool = False
