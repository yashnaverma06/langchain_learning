from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class Student(BaseModel):
    name: str = 'yashna' #"yashna" naam ki default value daal di
    age: Optional[int] = None
    email: EmailStr
    cgpa: float = Field(gt=0, lt=10, default = 5, description = "A decimal balue representing the cgpa of the student")

# new_student = {"name": "Yashna"} 
#gives output name='Yashna'
#new_student = {"name": 32} will give error as 32 is not in string format as pydantic does VALIDATION not representation

new_student = {"age": "20", "email": "abc@gmail.com", "cgpa": 9} #even if "32" is a string, it gets validated as pydantic is smart and accepts values that are actually integers but writen as string
student = Student(**new_student)

print(student)

student_dict = dict(student)
print(student_dict['age'])

#student_json = student.model_dump_json()