from pydantic import BaseModel
from typing import Optional

class Student(BaseModel):
    student_id: str
    first_name: str
    last_name: str
    age: int
    major: str
    gpa: Optional[float]
    attendance: float
    scholarship: int
    city: str
    status: str