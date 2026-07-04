from pydantic import BaseModel
from typing import Optional


class AcademicRecordCreate(BaseModel):
    student_id: str
    semester_id: int
    gpa: float
    cgpa: float
    credits_completed: int


class AcademicRecordUpdate(BaseModel):
    student_id: Optional[str] = None
    semester_id: Optional[int] = None
    gpa: Optional[float] = None
    cgpa: Optional[float] = None
    credits_completed: Optional[int] = None