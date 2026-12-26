# Write a lambda function which accepts one number and returns cube of that number.

cube = lambda num: num ** 3

def main():
    number = int(input("Enter the number: "))
    result = cube(number)
    print(f"Cube of {number} is : {result}")

if __name__ == "__main__":
    main()