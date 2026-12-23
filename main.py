from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
app = FastAPI()
class Student(BaseModel):
    student_id: int
    name: str
    department: str
    year: int
    email: str
Students= [
    Student(
        student_id=101,
        name="Arun",
        department="CSE",
        year=3,
        email="arun@gmail.com"
    ),
    Student(
        student_id=102,
        name="Arish",
        department="IT",
        year=2,
        email="arish@gmail.com"
    ),
    Student(
        student_id=103,
        name="baskar",
        department="ECE",
        year=2,
        email="baskar@gmail.com"
    )
]
@app.get("/Students")
def get_details():
    return Students
@app.get("/Students/{student_id}")
def get_student(student_id: int):
    for student in Students:
        if student.student_id == student_id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )
@app.put("/Students/{student_id}")
def update_student(student_id: int, updated_data: Student):
    for index, student in enumerate(Students):
        if student.student_id == student_id:

            if updated_data.student_id != student_id:
                raise HTTPException(
                    status_code=400,
                    detail="Student ID cannot be changed"
                )

            Students[index] = updated_data

            return {
                "message": "Student updated successfully",
                "student": Students[index]
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )
@app.post("/Students")
def add_student(new_student: Student):

    # Check whether student ID already exists
    for student in Students:
        if student.student_id == new_student.student_id:
            raise HTTPException(
                status_code=400,
                detail="Student ID already exists"
            )

    # Add new student
    Students.append(new_student)

    return {
        "message": "Student added successfully",
        "student": new_student
    }
@app.delete("/Students/{student_id}")
def delete_student(student_id: int):

    for index, student in enumerate(Students):
        if student.student_id == student_id:

            deleted_student = Students.pop(index)

            return {
                "message": "Student deleted successfully",
                "student": deleted_student
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )
