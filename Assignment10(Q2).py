def NaturalSum(No):
    Sum = 0
    for i in range(1,No + 1):
        Sum = Sum + i
    return Sum

def main():
    Num = int(input("Enter a Number : "))

    Result = NaturalSum(Num)

    print("Sum Of First Natural Number is : ",Result)

if __name__ == "__main__":
    main()