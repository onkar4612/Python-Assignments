def CountDigit(No):
    Count = 0

    while No > 0:
        No = No // 10
        Count = Count + 1
    return Count

def main():
    Num = int(input("Enter a Number : "))

    Result = CountDigit(Num)

    print("Number of Digits In a Number Are : ",Result)


if __name__ == "__main__":
    main()