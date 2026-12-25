
import asyncio
import time

async def get_courses():
    print("Fetching courses...")
    await asyncio.sleep(3)
    return ["Python", "ReactJS", "MySQL"]


async def get_faculty():
    print("Fetching faculty...")
    await asyncio.sleep(2)
    return ["Amit", "Rahul", "Sneha"]


async def get_schedules():
    print("Fetching schedules...")
    await asyncio.sleep(4)
    return ["09:00 AM", "11:00 AM", "02:00 PM"]


async def main():

    # Sequential execution
    print("Sequential Execution")
    start = time.time()

    courses = await get_courses()
    faculty = await get_faculty()
    schedules = await get_schedules()

    print("Courses:", courses)
    print("Faculty:", faculty)
    print("Schedules:", schedules)

    end = time.time()
    print("Sequential Time:", round(end - start, 2), "seconds")

    # Concurrent execution
    print("\nConcurrent Execution")
    start = time.time()

    task1 = asyncio.create_task(get_courses())
    task2 = asyncio.create_task(get_faculty())
    task3 = asyncio.create_task(get_schedules())

    courses, faculty, schedules = await asyncio.gather(
        task1, task2, task3
    )

    print("Courses:", courses)
    print("Faculty:", faculty)
    print("Schedules:", schedules)

    end = time.time()
    print("Concurrent Time:", round(end - start, 2), "seconds")


asyncio.run(main())
