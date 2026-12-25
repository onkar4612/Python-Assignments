def Area(L, B):
    return L * B

def main():
    Length = int(input("Enter Length : "))
    Width =  int(input("Enter Width : "))

    Result = Area(Length, Width)

    print("Area of Rectanglr is : ",Result)

if __name__ == "__main__":
    main()