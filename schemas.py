from pydantic import BaseModel
from typing import Optional

class PatientCreate(BaseModel):
    name: str
    age: int
    email: str
    phone: str
    doctor: str
    
class PatientUpdate(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    doctor: Optional[str] = None
    
    
class PatientResponse(BaseModel):
    id: int
    name: str
    age: int
    email: str
    phone: str
    doctor: str
    
    #This is a Pydantic configuration. It tells Pydantic: "You are allowed to build this schema from SQLAlchemy model objects.”
    class Config:
        from_attributes = True