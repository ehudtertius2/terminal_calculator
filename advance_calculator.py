import math

def menu():
    print("\npress '+' for penjumlahan")
    print("press '-' for pengurangan")
    print("press '*' for perkalian")
    print("press '/' for pembagian")
    print("press '^' for pangkat")
    print("press '%' for modulus")
    print("press 'sq' for kuadrat")
    print("press 'q' for quit")
    print("press 'history' for your history")
    print("press 'reset' for clear the history")
    print("press 'memo' for a saved history")


def add(a, b):
    return a + b

def min(a, b):
    return a - b

def times(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: division by zero!"
    return a / b

def power(a, b):
    return a ** b

def mod(a, b):
    return a % b

def squ(a):
    return math.sqrt(a)

def simpel(y):
    if isinstance(y, float) and y.is_integer():
        return int(y)
    return y



history = []
t = 1

while True:
    print("\n=== Advanced Calculator ===\n=== ~Terminal edition~ ===")
    menu()
    op = input("\nEnter Opration: ").lower()
    if op == "q":
        print("👋😚Bye, smart person!\n")
        break
    elif op == "history":
        if history:
            print("\n--calculator_History--")
            for x in history:
                print(x)
        else:
            print("no history yet")
        continue

    if op == "sq":
        num = float(input("Enter the number: "))
        r = squ(num)
        print(f"⚙️Equals = {simpel(r)}")
        history.append(f"sq({num}) = {r}")
        continue
    elif op == "reset":
        history.clear()
        print("❗History has been reset❗")
        continue
    elif op == "memo":
        try:
            with open("history.txt", "r") as memo:
                print("~ MEMORY ~")
                print(memo.read())
                continue
        except FileNotFoundError :
            print("❗MEMORY Not Founded❗\n try again later..")
            continue

    numA = float(input("Enter 1st number: "))
    numB = float(input("Enter 2nd number: "))

    if op == "+":
        eq = add(numA, numB)

    elif op == "-":
        eq = min(numA, numB)

    elif op == "*":
        eq = times(numA, numB)

    elif op == "/":
        eq = divide(numA, numB)

    elif op == "^":
        eq = power(numA, numB)

    elif op == "%":
        eq = mod(numA, numB)

    else:
        print("Error ❌")
        continue

    print(f"⚙️Equals: {simpel(eq)}")
    history.append(f"\n{t}. [ {numA} {op} {numB} = {simpel(eq)} ]")
    t += 1
    core = f"[ {simpel(numA)} {op} {simpel(numB)} = {simpel(eq)} ]\n"

    with open("history.txt", "a") as memo:
        memo.write(core)
