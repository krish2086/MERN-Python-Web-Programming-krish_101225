from pkg.maths import add as a

def function1():
    num1 = int(input("Enter num1 = "))
    num2 = int(input("Enter num2 = "))

    addition = a(num1, num2)

    print("Addition =", addition)

function1()