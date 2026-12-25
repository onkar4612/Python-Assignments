def CheckPrime(No):
    if No <= 1:
        return False

    for i in range(2, No):
        if No % i == 0:
            return False

    return True

def main():
    Num = int(input("Enter a Number : "))

    Result = CheckPrime(Num)

    if Result == True:
        print("Number is Prime")
    else:
        print("Number is Not Prime")

if __name__ == "__main__":
    main()