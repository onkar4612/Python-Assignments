def ChkDivisible(No):
    if No % 3 == 0 and No % 5 == 0:
        return True
    else:
        return False


def main():
    Num = int(input("Enter a Number : "))

    Result = ChkDivisible(Num)

    if Result == True:
        print("Number is Divisible by 3 and 5")
    else:
        print("Number is not Divisible by 3 and 5")


if __name__ == "__main__":
    main()