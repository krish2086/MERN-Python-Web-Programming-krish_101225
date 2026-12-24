
a = ("Krish", 23, "12th", 85)

print("Student Details:", a)

try:
    a[0] = "Rahul"
except TypeError:
    print("Tuple cannot be modified")
