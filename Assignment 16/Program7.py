# Write a program which contains one function that accept one number from the user and returns true if number is divisible by 5

def isDivisibleByFive(num):
    if num % 5 == 0:
        return True
    else:
        return False

def main():
    number = int(input("Enter the number: "))
    result = isDivisibleByFive(number)
    print(result)

if __name__ == "__main__":
    main()