from pydantic import BaseModel
from typing import Optional


class StudentHoldCreate(BaseModel):
    student_id: str
    hold_type: str
    reason: str
    status: str


class StudentHoldUpdate(BaseModel):
    student_id: Optional[str] = None
    hold_type: Optional[str] = None
    reason: Optional[str] = None
    status: Optional[str] = None