from pydantic import BaseModel
from typing import Optional


class BaseUpdateSchema(BaseModel):
    class Config:
        extra = "forbid"