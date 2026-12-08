from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from course_data import courses
import student_repo

app = FastAPI()

BASE_PATH = "/api"


# -----------------------------
# Pydantic Model
# -----------------------------
class Person(BaseModel):
    FirstName: str = Field(..., min_length=3, max_length=15)
    Address: str = Field(..., min_length=3, max_length=30)
    City: str = Field(..., min_length=3, max_length=20)


# -----------------------------
# Student APIs
# -----------------------------
@app.get(f"{BASE_PATH}/students")
def get_all_students():
    return student_repo.get_persons()


@app.post(f"{BASE_PATH}/students")
def create_student(person: Person):
    try:
        return student_repo.insert_person(person)
    except Exception as e:
        return {
            "error": str(e)
        }

@app.put("/api/students/{person_id}")
def update_student(person_id: int, person: Person):
    return student_repo.update_person(person_id, person)


@app.delete("/api/students/{person_id}")
def delete_student(person_id: int):
    return student_repo.delete_person(person_id)

# -----------------------------
# Welcome APIs
# -----------------------------

@app.get("/")
def home():
    return {"status": "FastAPI is running"}

@app.get("/welcome")
def welcome_msg():
    return {
        "message": "Welcome to FastAPI"
    }


@app.get("/greet")
def greet_msg():
    return {
        "message": "Welcome to Ashok IT"
    }


# -----------------------------
# Course APIs
# -----------------------------
@app.get("/courses")
def get_courses():
    return courses


# Path Parameter
@app.get("/courses/{course_id}")
def get_course_by_id(course_id: int):
    course = courses.get(course_id)

    if course is None:
        raise HTTPException(
            status_code=404,
            detail="Course Not Found"
        )

    return course


# Query Parameter
@app.get("/course")
def get_course(course_id: int):
    course = courses.get(course_id)

    if course is None:
        raise HTTPException(
            status_code=404,
            detail="Course Not Found"
        )

    return course