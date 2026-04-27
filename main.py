from fastapi import FastAPI, Query
import random
import string
from data import big_data_students as students


# Fast API app instance
app = FastAPI(title="Students Data API")


# Health check 
@app.get("/")
def home():
    return {"message": "API is running"}


# Returns a full list of student objects (dictionaries with id, name, age,grade)
@app.get("/students")
def get_students():
    return students


# Returns a list of student names only
@app.get("/students/names")
def get_student_names():
    return {"names": [s["name"] for s in students]}


# Returns the youngest student(s) - if there are multiple with the same age, return them all
@app.get("/students/youngest")
def get_youngest_student():
    min_age = min(s["age"] for s in students)
    youngest_students = [{"name": s["name"], "age": s["age"]} for s in students if s["age"] == min_age]
    return {"students": youngest_students}


# Returns the oldest student(s) - if there are multiple with the same age, return them all
@app.get("/students/oldest")
def get_oldest_student():
    max_age = max(s["age"] for s in students)
    oldest_students = [{"name": s["name"], "age": s["age"]} for s in students if s["age"] == max_age]
    return {"students": oldest_students}


# Returns a list of names of students who get grade 10
@app.get("/students/grade-10")
def get_grade_10_students():
    return {"names": [s["name"] for s in students if s["grade"] == 10]}


# Returns a student object by id
@app.get("/students/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return student
    return {"error": "Student not found"}


# Returns the total number of students and the average grade
@app.get("/stats")
def get_avg_grade():
    total_students = len(students)
    avg_grade = sum(student["grade"] for student in students) / total_students
    return {"total_students": total_students, "average_grade": avg_grade}


# Returns a random number between min and max entered by user
@app.get("/random-number")
def random_number(min: int = Query(1), max: int = Query(100)):
    return {"number": random.randint(min, max)}


# Generate a random password of user specified length
@app.get("/generate-password")
def generate_password(length: int = 12):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = "".join(random.choice(characters) for _ in range(length))
    return {"password": password}
