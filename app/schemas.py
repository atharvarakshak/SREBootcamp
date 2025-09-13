from pydantic import BaseModel, EmailStr
from typing import Optional

class StudentSchema(BaseModel):
    name: str
    age: Optional[int] = None
    email: EmailStr

class UpdateStudentSchema(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    email: Optional[EmailStr] = None
