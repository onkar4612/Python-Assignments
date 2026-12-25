def Reverse(No):
    Rev = 0

    while No > 0:
        Digit = No % 10
        Rev = Rev * 10 + Digit
        No = No // 10

    return Rev


def ChkPalindrome(No):
    if No == Reverse(No):
        return True
    else:
        return False


def main():
    Num = int(input("Enter a Number : "))

    Result = ChkPalindrome(Num)

    if Result == True:
        print("Number is Palindrome")
    else:
        print("Number is Not Palindrome")


if __name__ == "__main__":
    main()