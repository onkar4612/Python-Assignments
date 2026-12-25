def ChkVovel(ch):
    if ch in 'aeiouAEIOU':
        return "Vowel"
    elif ch.isalpha() and len(ch) == 1:
        return "Consonant"
    else:
        return "Invalid Input"


def main():
    ch = input("Enter a Character : ")

    Result = ChkVovel(ch)

    print(ch,"Is a",Result)


if __name__ == "__main__":
    main()