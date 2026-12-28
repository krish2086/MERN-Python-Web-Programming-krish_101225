from fastapi import FastAPI, Request
from pydantic import BaseModel
from database import get_connection
from utils import success, error
from dotenv import load_dotenv
import os
import uvicorn

load_dotenv()

app = FastAPI()


class User(BaseModel):
    name: str
    email: str
    role: str


@app.middleware("http")
async def database_middleware(request: Request, call_next):
    db = get_connection()
    request.state.db = db

    try:
        response = await call_next(request)
        return response
    finally:
        db.close()


@app.get("/users")
def get_users(request: Request):
    db = request.state.db

    with db.cursor(dictionary=True) as cursor:
        cursor.execute("SELECT id, name, email, role FROM users")
        users = cursor.fetchall()

        if users:
            return success(users)
        else:
            return error("Users not found")


@app.get("/users/{user_id}")
def get_user(user_id: int, request: Request):
    db = request.state.db

    with db.cursor(dictionary=True) as cursor:
        cursor.execute(
            "SELECT id, name, email, role FROM users WHERE id = %s",
            (user_id,)
        )
        user = cursor.fetchone()

        if user:
            return success(user)
        else:
            return error("User not found")


@app.post("/users")
def add_user(user: User, request: Request):
    db = request.state.db

    with db.cursor() as cursor:
        cursor.execute(
            "INSERT INTO users (name, email, role) VALUES (%s, %s, %s)",
            (user.name, user.email, user.role)
        )
        db.commit()

        return success("User added successfully")


@app.put("/users/{user_id}")
def update_user(user_id: int, user: User, request: Request):
    db = request.state.db

    with db.cursor() as cursor:
        cursor.execute(
            "UPDATE users SET name=%s, email=%s, role=%s WHERE id=%s",
            (user.name, user.email, user.role, user_id)
        )
        db.commit()

        if cursor.rowcount > 0:
            return success("User updated successfully")
        else:
            return error("User not found")


@app.delete("/users/{user_id}")
def delete_user(user_id: int, request: Request):
    db = request.state.db

    with db.cursor() as cursor:
        cursor.execute(
            "DELETE FROM users WHERE id=%s",
            (user_id,)
        )
        db.commit()

        if cursor.rowcount > 0:
            return success("User deleted successfully")
        else:
            return error("User not found")


if __name__ == "__main__":
    uvicorn.run(
        "demo1:app",
        host="127.0.0.1",
        port=int(os.getenv("PORT", 5000)),
        reload=True
    )