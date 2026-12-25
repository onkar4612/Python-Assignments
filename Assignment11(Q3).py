def SumDigit(No):
    Sum = 0

    while No > 0:
        Digit = No % 10
        Sum = Sum + Digit
        No = No // 10
    return Sum

def main():
    Num = int(input("Enter a Number : "))

    Result = SumDigit(Num)

    print("Sum of Digit is : ",Result)


if __name__ == "__main__":
    main()