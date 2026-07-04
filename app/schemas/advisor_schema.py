from pydantic import BaseModel
from typing import Optional


class AdvisorCreate(BaseModel):
    student_id: str
    advisor_person_id: str
    assigned_date: str
    status: str


class AdvisorUpdate(BaseModel):
    student_id: Optional[str] = None
    advisor_person_id: Optional[str] = None
    assigned_date: Optional[str] = None
    status: Optional[str] = None