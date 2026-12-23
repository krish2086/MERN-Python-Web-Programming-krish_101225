def calculate(a, b):
    addition = a + b
    subtraction = a - b
    multiplication = a * b

    if b != 0:
        division = a / b
    else:
        division = "Cannot divide by zero"

    return addition, subtraction, multiplication, division


num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

add, sub, mul, div = calculate(num1, num2)

print("Addition =", add)
print("Subtraction =", sub)
print("Multiplication =", mul)
print("Division =", div)