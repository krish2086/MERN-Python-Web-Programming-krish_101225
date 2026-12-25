
import time

print("Application Started")

def get_courses():
    print("Fetching courses...")
    time.sleep(3)

    return ["Python", "ReactJS", "MySQL"]


courses = get_courses()

print("Courses:", courses)

print("Application Completed")
