# Write a lambda function which accepts two numbers and returns maximum number.

max_number = lambda num1, num2: num1 if num1 > num2 else num2

def main():
    no1 = int(input("Enter the first number: "))
    no2 = int(input("Enter the second number: "))
    result = max_number(no1, no2)
    print(f"Maximum number is : {result}")

if __name__ == "__main__":
    main()