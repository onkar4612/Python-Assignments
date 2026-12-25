def Addition(a, b):
    return a + b


def Subtraction(a, b):
    return a - b


def Multiplication(a, b):
    return a * b


def Division(a, b):
    return a / b


def main():
    Num1 = float(input("Enter First Number: "))
    Num2 = float(input("Enter Second Number: "))

    print("Addition =", Addition(Num1, Num2))
    print("Subtraction =", Subtraction(Num1, Num2))
    print("Multiplication =", Multiplication(Num1, Num2))

    if Num2 != 0:
        print("Division =", Division(Num1, Num2))
    else:
        print("Division not possible (Cannot divide by zero)")


if __name__ == "__main__":
    main()