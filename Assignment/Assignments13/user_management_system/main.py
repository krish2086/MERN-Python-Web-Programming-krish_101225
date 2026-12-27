from fastapi import FastAPI
from pydantic import BaseModel
from database import get_connection

app = FastAPI()

class User(BaseModel):
    name: str
    email: str
    role: str


# Q4: Get all users

@app.get("/users")
def get_users():
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM users")

    users = cursor.fetchall()

    cursor.close()
    db.close()

    return users


# Q5: Get ADMIN users

@app.get("/admins")
def get_admins():
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM users WHERE role='ADMIN'")

    users = cursor.fetchall()

    cursor.close()
    db.close()

    return users


# Q5: Get STAFF users

@app.get("/staff")
def get_staff():
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM users WHERE role='STAFF'")

    users = cursor.fetchall()

    cursor.close()
    db.close()

    return users


# Q5: Get STUDENT users

@app.get("/students")
def get_students():
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM users WHERE role='STUDENT'")

    users = cursor.fetchall()

    cursor.close()
    db.close()

    return users