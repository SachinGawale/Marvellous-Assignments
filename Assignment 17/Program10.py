# Write a program which accepts number from use and return addition number of digits in that number

def SumDigits(num):
    sum = 0
    num = abs(num)

    while num != 0:
        digit = num % 10
        sum = sum + digit
        num = num // 10

    return sum


def main():
    number = int(input("Enter the number: "))

    result = SumDigits(number)

    print("Addition of digits:", result)


if __name__ == "__main__":
    main()