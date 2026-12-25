def PrintNumbersrev(No):
    for i in range(No, 0, -1):
        print(i)

def main():
    Num = int(input("Enter First Number: "))

    PrintNumbersrev(Num)

if __name__ == "__main__":
    main()