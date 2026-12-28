from fastapi import FastAPI
from pydantic import BaseModel
from database import get_connection

app = FastAPI()


class User(BaseModel):
    name: str
    email: str
    role: str


# GET ALL USERS

@app.get("/users")
def get_users():

    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM users")

    data = cursor.fetchall()

    cursor.close()
    db.close()

    return data


# GET USER BY ID

@app.get("/users/{id}")
def get_user(id: int):

    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM users WHERE id=%s", (id,))

    data = cursor.fetchone()

    cursor.close()
    db.close()

    if data is None:
        return {"message": "User not found"}

    return data


# POST USER

@app.post("/users")
def add_user(user: User):

    db = get_connection()
    cursor = db.cursor()

    query = "INSERT INTO users (name, email, role) VALUES (%s, %s, %s)"

    values = (user.name, user.email, user.role)

    cursor.execute(query, values)

    db.commit()

    cursor.close()
    db.close()

    return {"message": "User added successfully"}


# PUT USER

@app.put("/users/{id}")
def update_user(id: int, user: User):

    db = get_connection()
    cursor = db.cursor()

    query = """
    UPDATE users
    SET name=%s, email=%s, role=%s
    WHERE id=%s
    """

    values = (user.name, user.email, user.role, id)

    cursor.execute(query, values)

    db.commit()

    updated = cursor.rowcount

    cursor.close()
    db.close()

    if updated == 0:
        return {"message": "User not found"}

    return {"message": "User updated successfully"}


# DELETE USER

@app.delete("/users/{id}")
def delete_user(id: int):

    db = get_connection()
    cursor = db.cursor()

    cursor.execute("DELETE FROM users WHERE id=%s", (id,))

    db.commit()

    deleted = cursor.rowcount

    cursor.close()
    db.close()

    if deleted == 0:
        return {"message": "User not found"}

    return {"message": "User deleted successfully"}