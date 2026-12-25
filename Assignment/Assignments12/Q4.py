from fastapi import FastAPI
import time

app = FastAPI()

@app.get("/courses/sync")
def get_courses():
    print("Request Started")

    time.sleep(3)

    print("Request Completed")

    return {
        "courses": ["Python", "ReactJS", "MySQL"]
    }