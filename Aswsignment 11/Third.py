# Write a program which accepts one number and prints sum of digits.

def sum_of_digits(num):
    total = 0
    while num > 0:
        digit = num % 10
        total += digit
        num //= 10
    return total

def main():
    number = int(input("Enter a number: "))
    result = sum_of_digits(number)
    print(f"The sum of digits in {number} is: {result}")   

if __name__ == "__main__":
    main()