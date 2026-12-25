def ChkPerfect(No):
    Sum = 0

    for i in range(1, No):
        if No % i == 0:
            Sum = Sum + i

    if Sum == No:
        return "Perfect Number"
    else:
        return "Not a Perfect Number"


def main():
    Num = int(input("Enter a Number: "))

    Result = ChkPerfect(Num)

    print(Num, "is", Result)


if __name__ == "__main__":
    main()