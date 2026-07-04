from pydantic import BaseModel
from typing import Optional


class NotificationCreate(BaseModel):
    student_id: str
    title: str
    message: str
    is_read: bool = False


class NotificationUpdate(BaseModel):
    student_id: Optional[str] = None
    title: Optional[str] = None
    message: Optional[str] = None
    is_read: Optional[bool] = None