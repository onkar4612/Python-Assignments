def Reverse(No):
    Rev = 0

    while No > 0:
        Digit = No % 10
        Rev = Rev * 10 + Digit
        No = No // 10

    return Rev

def main():
    Num = int(input("Enter a Number : "))

    Result = Reverse(Num)

    print("Reverse of Number is : ", Result)


if __name__ == "__main__":
    main()