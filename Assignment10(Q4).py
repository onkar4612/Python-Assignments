def Even(No):
    for i in range(2, No +1, 2):
        print(i)

def main():
    Num = int(input("Enter a Number : "))

    Even(Num)

if __name__ == "__main__":
    main()