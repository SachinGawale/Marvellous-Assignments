# Write a program which accept number from user and check whether that number is positive or negative or zero

def ChkNum(num):
    if num > 0:
        return "Possitive number"
    elif num < 0:
        return "Negative number"
    else:
        return "Zero"

def main():
    number = int(input("Enter the number: "))
    result = ChkNum(number)
    print(result)

if __name__ == "__main__":
    main()