def AreaCircle(R, PI = 3.14):
    return PI * R * R 

def main():
    Radius = float(input("Enter Radius : "))
    
    Result = AreaCircle(Radius)

    print("Area of Circle is : ",Result)

if __name__ == "__main__":
    main()