
def aesthetic(r):
    if isinstance(r, float) and r.is_integer():
        return int(r)
    return r

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: division by zero!"
    return a / b

print("Simple Calculator")
print("Operations: +, -, *, /")

while True:
    op = input("\nEnter operation (+, -, *, /) or 'q' to quit: ")
    if op == "q":
        print("Bye! 👋")
        break

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if op == "+":
        print(f"Equals = {aesthetic(add(num1, num2))}")
    elif op == "-":
        print(f"Equals = {aesthetic(subtract(num1, num2))}")
    elif op == "*":
        print(f"Equals = {aesthetic(multiply(num1, num2))}")
    elif op == "/":
        print(f"Equals = {aesthetic(divide(num1, num2))}")
    else:
        print("Invalid operation, try again!")

