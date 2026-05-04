from fastapi import FastAPI
app=FastAPI(
    title="My First AI API",
    description="A beginner-friendly REST API built with FastAPI",
    version="1.0.0"
)
@app.get("/")
def read_root():
    return {"message": "hello pakistang "}
#hello worls

# from fastapi import FastAPI, HTTPException
# from pydantic import BaseModel, Field, field_validator
# from typing import Optional, List
# from pydantic import validator
 
# # Create the FastAPI app
# app = FastAPI(
#     title="Student Management API",
#     description="A fully-typed REST API to manage students",
#     version="1.0.0"
# )
# # Pydantic model for creating a new student
# class StudentCreate(BaseModel):
#     name: str = Field(..., min_length=2, max_length=50, description="Full name")
#     age: int = Field(..., ge=5, le=100, description="Age must be between 5 and 100")
#     course: str = Field(..., description="The course the student is enrolled in")
#     email: str = Field(..., description="Student email address")
#     grade: Optional[float] = Field(None, ge=0.0, le=100.0, description="Grade out of 100")
#     phone_number:Optional[str]=Field(...,description="should be of 11 digits if phone number and if telephone number then 10")

#     # @field_validator('email')  
#     # @classmethod               
#     # def email_must_be_valid(cls, e):  
#     #     if not (e.endswith('@gmail.com') or e.endswith('@yahoo.com')):
#     #         raise ValueError('Email must be Gmail or Yahoo')
#     #     return e
 
# # class StudentCreate(BaseModel):
# #     email: str
 
# #     @validator('email')
# #     def email_must_be_valid(cls, v):
# #         if not (v.endswith('@gmail.com') or v.endswith('@yahoo.com')):
# #             raise ValueError('Email must be Gmail or Yahoo')
# #         return v



# # Pydantic model for updating a student (all fields optional)
# class StudentUpdate(BaseModel):
#     name: Optional[str] = Field(None, min_length=2, max_length=50)
#     age: Optional[int] = Field(None, ge=5, le=100)
#     course: Optional[str] = None
#     email: Optional[str] = None
#     grade: Optional[float] = Field(None, ge=0.0, le=100.0)
 
# # Full student model (includes the ID)
# class Student(BaseModel):
#     id: int
#     name: str
#     age: int
#     course: str
#     email: str
#     grade: Optional[float] = None
# # In-memory "database" — a simple dictionary    
# students_db: dict = {}
# student_id_counter: int = 1  # Auto-incrementing ID
# @app.get("/students", response_model=List[Student], tags=["Students"])
# def get_all_students():
#     """
#     📋 Retrieve a list of ALL students.
#     Returns an empty list if no students exist.
#     """
#     return list(students_db.values())

# @app.get("/students/search", response_model=list[Student],tags=["students"])
# def search_students(course: Optional[str]=None):
#     if not students_db:
#         return{"message":"no students found","students":[]}
#     students=List[students_db.values()]
#     if course:
#         students=[s for s in students if s.course==course]
#     return students

# @app.get("/students/{student_id}", response_model=Student, tags=["Students"])
# def get_student(student_id: int):
#     """
#     🔍 Retrieve a SINGLE student by their ID.
#     Raises a 404 error if the student is not found.
#     """
#     if student_id not in students_db:
#         raise HTTPException(
#             status_code=404,
#             detail=f"Student with ID {student_id} not found"
#         )
#     return students_db[student_id]
# @app.post("/students", response_model=Student, status_code=201, tags=["Students"])
# def create_student(student: StudentCreate):
#     """
#     ➕ Create a NEW student record.
#     Returns the created student with their assigned ID.
#     """
#     global student_id_counter
 
#     # Build the student object with the new ID
#     new_student = Student(
#         id=student_id_counter,
#         **student.dict()   # Unpack all fields from the request body
#     )
 
#     # Save to our "database"
#     students_db[student_id_counter] = new_student
#     student_id_counter += 1
 
#     return new_student
# @app.put("/students/{student_id}", response_model=Student, tags=["Students"])
# def update_student(student_id: int, student_update: StudentUpdate):
#     """
#     ✏️ Update an EXISTING student's information.
#     Only fields that are provided will be updated.
#     """
#     if student_id not in students_db:
#         raise HTTPException(status_code=404, detail=f"Student {student_id} not found")
 
#     # Get the existing student
#     existing_student = students_db[student_id]
 
#     # Only update fields that were actually sent (not None)
#     update_data = student_update.dict(exclude_unset=True)
 
#     # Merge the updates with existing data
#     updated_student = existing_student.copy(update=update_data)
#     students_db[student_id] = updated_student
 
#     return updated_student
# @app.delete("/students/{student_id}", tags=["Students"])
# def delete_student(student_id: int):
#     """
#     🗑️ DELETE a student record permanently.
#     Returns a confirmation message.
#     """
#     if student_id not in students_db:
#         raise HTTPException(status_code=404, detail=f"Student {student_id} not found")
 
#     deleted_student = students_db.pop(student_id)
#     return {
#         "message": f"Student '{deleted_student.name}' deleted successfully",
#         "success": True
#     }
# @app.get("/", tags=["General"])
# def root():
#     return {
#         "message": "🎓 Student Management API is running!",
#         "docs": "Visit /docs for Swagger UI",
#         "total_students": len(students_db)
#     }
 
# @app.get("/health", tags=["General"])
# def health_check():
#     return {
#         "status": "healthy",
#         "total_students": len(students_db)
#     }
# @app.get("/students/count",tags=["Students"])
# def get_total_student_count():
#     return {"count": len(students_db)}

# @app.get("/students/top")
# def get_top_students():
#     if not students_db:
#         return {"message": "No students found", "top_students": []}
#     #sort student by grade and return top 3 students
#     top_students = sorted(
#         students_db.values(),
#         key=lambda s: s.grade if s.grade is not None else -1,
#         reverse=True
#     )[:3]
 
#     return {"top_students": top_students}

# @app.get("/students/stats", tags=["Students"])
# def get_student_statistics():
#     if not students_db:
#         return{"message":"No students found","statistics":{}}
#     students=list(students_db.values())
#     students_with_grades=[s for s in students if s.grade is not None]

#     total_students=len(students)
#     if not students_with_grades:
#         return{
#             "total_students":total_students,
#             "message":"No grades recorded yet"
#         }
#     grades=[s.grade for s in students_with_grades]
#     average_grade=sum(grades)/len(grades)
#     top_student=max(students_with_grades,key=lambda s:s.grade)              
#     lowest_student=min(students_with_grades,key=lambda s:s.grade)   
#     return{
#         "total_students":total_students,
#         "students_with_grades":len(students_with_grades),
#         "average_grade":round(average_grade,2),
#         "highest_grade":{
#             "name":top_student.name,
#             "grade":top_student.grade
#         },
#         "lowest_grade":{
#             "name":lowest_student.name,
#             "grade":lowest_student.grade
#         }
#     }
# @app.post("/students/bulk",response_model=List[Student],status_code=201,tags=["Students"])
# def create_students_bulk(students: List[Student]):
#     created_students = []
#     for student in students:
#         if student.id in students_db:
#             raise HTTPException(status_code=400, detail=f"Student with ID {student.id} already exists")
#         students_db[student.id] = student
#         created_students.append(student)
#     return created_students



