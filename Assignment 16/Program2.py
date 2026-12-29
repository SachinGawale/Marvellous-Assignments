# Write a program which contains one function named as ChkNum() which accepts one parameter as a number. If number is even then it should display "Even number" otherwise display odd number on console


def ChkNum(num):
    if num % 2 == 0:
        return True
    else:
        return False

def main():
    number = int(input("Enter the number : "))
    result = ChkNum(number)

    if result:
        print(f"Even number")
    else:
        print(f"Odd number")

if __name__ == "__main__":
    main()