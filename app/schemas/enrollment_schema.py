from pydantic import BaseModel
from typing import Optional


class EnrollmentCreate(BaseModel):
    student_id : str
    section_id : int
    semester_id : int
    enrollment_date : str
    status : str

class EnrollmentUpdate(BaseModel):
    student_id: Optional[str] = None
    section_id: Optional[int] = None
    semester_id: Optional[int] =None
    enrollment_date: Optional[str] = None
    status: Optional[str] = None