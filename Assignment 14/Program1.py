# Write a lambda function which accepts one number and returns square of that number.

square = lambda num: num ** 2

def main():
    number = int(input("Enter the number: "))
    result = square(number)
    print(f"Square of {number} is {result}")

if __name__ == "__main__":
    main()
