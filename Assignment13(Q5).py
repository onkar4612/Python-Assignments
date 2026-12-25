def ChkGrade(Marks):
    if Marks >= 75:
        return "Distinction"
    elif Marks >= 60:
        return "First Class"
    elif Marks >= 50:
        return "Second Class"
    elif Marks < 50:
        return "Fail"


def main():
    Marks = float(input("Enter a Marks: "))

    Result = ChkGrade(Marks)

    print("Grade =", Result)

if __name__ == "__main__":
    main()