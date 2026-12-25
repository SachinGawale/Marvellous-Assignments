# Write a program which accepts one number and prints count of digits in that number.

def count_digits(num):  
    count = 0
    while num > 0:
        num //= 10
        count += 1
    return count

def main():
    number = int(input("Enter a number: "))
    digit_count = count_digits(number)
    print(f"The count of digits in {number} is: {digit_count}")

if __name__ == "__main__":
    main()