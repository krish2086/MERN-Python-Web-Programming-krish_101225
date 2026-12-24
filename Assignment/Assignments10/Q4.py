
student = {
    "Name": "Krish",
    "Roll Number": 23,
    "Standard": "12th",
    "Marks": 85
}

print(student)

print("Keys and Values:")
for k, v in student.items():
    print(k, ":", v)

student["Marks"] = 90
student["City"] = "Mumbai"

print("Updated Dictionary:", student)
