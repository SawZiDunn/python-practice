from pydantic import BaseModel
from typing import Optional

class RegisterRequest(BaseModel):
    id: int
    name: str
    password: str

class LoginRequest(BaseModel):
    id: int
    password: str

class EnrollmentRequest(BaseModel):
    id: int
    score: float

class NewCourseRequest(BaseModel):
    id: int
    name: str
    credit: float
    gradeSchema: Optional[str] = None  # Optional