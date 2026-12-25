from fastapi import FastAPI
import asyncio

app = FastAPI()

@app.get("/courses/async")
async def get_courses():
    print("Request Started")

    await asyncio.sleep(3)

    print("Request Completed")

    return {
        "courses": ["Python", "ReactJS", "MySQL"]
    }