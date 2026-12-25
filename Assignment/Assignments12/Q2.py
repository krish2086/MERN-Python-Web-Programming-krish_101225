
import asyncio

async def get_faculty():
    print("Fetching faculty information...")
    await asyncio.sleep(3)

    return ["Amit", "Rahul", "Sneha"]


async def main():
    print("Application Started")

    faculty = await get_faculty()

    print("Faculty:", faculty)
    print("Application Completed")


asyncio.run(main())
