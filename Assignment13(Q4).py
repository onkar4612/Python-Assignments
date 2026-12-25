def Binary(No):
    return bin(No)[2:]


def main():
    Num = int(input("Enter a Number: "))

    Result = Binary(Num)

    print("Binary Equivalent =", Result)


if __name__ == "__main__":
    main()