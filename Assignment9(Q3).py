def Square(No):
    return No * No

def main():
    Num = int(input("Enter a Number : "))

    Result = Square(Num)

    print("Square is : ",Result)


if __name__ == "__main__":
    main()