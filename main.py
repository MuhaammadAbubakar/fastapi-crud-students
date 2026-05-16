from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, List

app = FastAPI(
    title="Student Management System API",
    description="A simple CRUD API for managing students using FastAPI",
    version="1.0.0"
)

# ─── In-memory "database" ───────────────────────────────────────────────────
students_db: dict = {}
id_counter: int = 1


# ─── Pydantic Models ────────────────────────────────────────────────────────
class StudentCreate(BaseModel):
    name: str
    email: str
    course: str
    semester: int


class StudentUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    course: Optional[str] = None
    semester: Optional[int] = None


class StudentResponse(BaseModel):
    id: int
    name: str
    email: str
    course: str
    semester: int


# ─── Routes ─────────────────────────────────────────────────────────────────

@app.get("/", tags=["Root"])
def root():
    return {"message": "Welcome to Student Management System API"}


# CREATE - Add a new student
@app.post("/students/", response_model=StudentResponse, status_code=201, tags=["Students"])
def create_student(student: StudentCreate):
    global id_counter
    new_student = {"id": id_counter, **student.dict()}
    students_db[id_counter] = new_student
    id_counter += 1
    return new_student


# READ ALL - Get all students
@app.get("/students/", response_model=List[StudentResponse], tags=["Students"])
def get_all_students():
    return list(students_db.values())


# READ ONE - Get student by ID
@app.get("/students/{student_id}", response_model=StudentResponse, tags=["Students"])
def get_student(student_id: int):
    if student_id not in students_db:
        raise HTTPException(status_code=404, detail=f"Student with ID {student_id} not found")
    return students_db[student_id]


# UPDATE - Update student info
@app.put("/students/{student_id}", response_model=StudentResponse, tags=["Students"])
def update_student(student_id: int, student: StudentUpdate):
    if student_id not in students_db:
        raise HTTPException(status_code=404, detail=f"Student with ID {student_id} not found")
    existing = students_db[student_id]
    updated_data = student.dict(exclude_unset=True)
    existing.update(updated_data)
    students_db[student_id] = existing
    return existing


# DELETE - Remove a student
@app.delete("/students/{student_id}", tags=["Students"])
def delete_student(student_id: int):
    if student_id not in students_db:
        raise HTTPException(status_code=404, detail=f"Student with ID {student_id} not found")
    del students_db[student_id]
    return {"message": f"Student with ID {student_id} has been deleted successfully"}
