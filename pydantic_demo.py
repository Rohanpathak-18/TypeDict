from attrs import field
from pydantic import BaseModel, EmailStr,Field
from typing import Optional


class Student(BaseModel):
    name: str = "rohan"
    age: Optional[int] = None
    email: EmailStr 
    cgpa: float = Field(default=0.0, ge=0.0, le=10.0)  # cgpa must be between 0.0 and 10.0
    

# new_student = {'age': 20}
# new_student = {'email': 'abc'}      #this will raise a validation error because 'abc' is not a valid email address

new_student = {'age': '20'} #implicitly converts the string '32' to an integer 32
new_student = {'email': 'rohan@example.com', 'cgpa': 8.5}

student = Student(**new_student)

# student_dict = dict(student)  # Convert the Pydantic model to a dictionary

# print(student_dict)

print(student)