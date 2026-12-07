from pydantic import BaseModel, field_validator, Field
from typing import Optional

class Blog(BaseModel):
    id: int
    title: str
    content: str

class Subject(BaseModel):
    id: int
    title: str

class Student(BaseModel):
    id: int
    name: str
    age: int
    enrolledSubjects: Optional[list[Subject]] = []

class CreateStudent(BaseModel):
    name: Optional[str] = None # if we want it optional, we need both optional and None
    age: int
        
    @field_validator("age")
    def checkAge(cls, x):
        if x is None or x <= 0 or x> 100:
            raise(ValueError("Age is not defined!"))
        return x
    
class CreateSubject(BaseModel):
    id: int 
    title: str

    @field_validator("id")
    def validateId(cls, x):
        if not x:
            raise(ValueError("Please provide subject id"))
        return x
        
    @field_validator("title")
    def validateTitle(cls, x):
        if not x or not x.strip():
            raise(ValueError("Title must be provided and cannot be blank"))
        return x
    
class EnrollSubject(BaseModel):
    student_id: int
    subject_id: int






    
