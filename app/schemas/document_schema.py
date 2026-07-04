from pydantic import BaseModel
from typing import Optional


class DocumentCreate(BaseModel):
    student_id: str
    document_type: str
    file_path: str
    verification_status: str


class DocumentUpdate(BaseModel):
    student_id: Optional[str] = None
    document_type: Optional[str] = None
    file_path: Optional[str] = None
    verification_status: Optional[str] = None