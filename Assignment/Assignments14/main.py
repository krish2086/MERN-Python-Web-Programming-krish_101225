
from fastapi import FastAPI
from pydantic import BaseModel
from database import get_connection

app = FastAPI()


class Course(BaseModel):
    course_name: str
    duration: str
    fees: float
    category: str
    status: str


# Q4: Get all courses
@app.get("/courses")
def get_courses():
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM courses")
    result = cursor.fetchall()

    cursor.close()
    db.close()

    return result


# Q5: Get active courses
@app.get("/active-courses")
def active_courses():
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM courses WHERE status='ACTIVE'")
    result = cursor.fetchall()

    cursor.close()
    db.close()

    return result


# Get inactive courses
@app.get("/inactive-courses")
def inactive_courses():
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM courses WHERE status='INACTIVE'")
    result = cursor.fetchall()

    cursor.close()
    db.close()

    return result


# Get internship courses
@app.get("/internship-courses")
def internship_courses():
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM courses WHERE category='INTERNSHIP'")
    result = cursor.fetchall()

    cursor.close()
    db.close()

    return result


# Get affordable courses
@app.get("/affordable-courses")
def affordable_courses():
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM courses WHERE fees < 10000")
    result = cursor.fetchall()

    cursor.close()
    db.close()

    return result


# Get course names and duration
@app.get("/course-names")
def course_names():
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT course_name, duration FROM courses")
    result = cursor.fetchall()

    cursor.close()
    db.close()

    return result


# Get sorted courses by fees
@app.get("/sorted-courses")
def sorted_courses():
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM courses ORDER BY fees ASC")
    result = cursor.fetchall()

    cursor.close()
    db.close()

    return result
