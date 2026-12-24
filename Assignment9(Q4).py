def Cube(No):
    return No * No * No


def main():
    Num = int(input("Enter a Number : "))

    Result = Cube(Num)

    print("Cube of Num is ",Result)


if __name__ == "__main__":
    main()