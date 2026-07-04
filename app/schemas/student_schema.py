from pydantic import BaseModel
from typing import Optional
from datetime import date


class AttendanceCreate(BaseModel):
    student_id : str
    section_id : int
    attendance_date : date
    status : str
    remarks : Optional[str] = None


class AttendanceUpdate(BaseModel):
    student_id : Optional[str] = None
    section_id: Optional[int] = None
    attendance_date: Optional[date] = None
    status: Optional[str] = None
    remarks: Optional[str] = None
