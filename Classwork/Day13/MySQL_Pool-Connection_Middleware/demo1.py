
from fastapi import FastAPI, Request
from pydantic import BaseModel
from database import get_connection
from dotenv import load_dotenv
import os
import uvicorn

load_dotenv()

app = FastAPI()


class User(BaseModel):
    name: str
    email: str
    role: str


# Database Middleware
@app.middleware("http")
async def database_middleware(request: Request, call_next):
    db = get_connection()
    print("Database get connected")

    request.state.db = db

    try:
        response = await call_next(request)
        return response
    finally:
        db.close()


# Get all users
@app.get("/users")
def get_users(request: Request):
    db = request.state.db
    cursor = db.cursor(dictionary=True)

    sql = "SELECT id, name, email, role FROM users"
    cursor.execute(sql)

    user = cursor.fetchall()
    cursor.close()

    return user


# Start Server
if __name__ == "__main__":
    uvicorn.run(
        "demo1:app",
        host="127.0.0.1",
        port=int(os.getenv("PORT", 5000)),
        reload=True
    )
