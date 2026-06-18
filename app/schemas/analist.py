from pydantic import BaseModel
from uuid import UUID

class AnalystCreate(BaseModel):
    name: str
    badge_number: str
    role: str

class AnalystResponse(BaseModel):
    id: UUID
    name: str
    badge_number: str
    role: str

    class Config:
        from_attributes = True