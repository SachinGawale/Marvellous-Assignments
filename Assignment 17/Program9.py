# Write a program which accepts number from use and return number of digits in that number

def CountDigits(num):
    count = 0

    if num == 0:
        return 1

    while num != 0:
        num = num // 10
        count = count + 1

    return count


def main():
    number = int(input("Enter the number: "))

    result = CountDigits(number)

    print("Number of digits:", result)
