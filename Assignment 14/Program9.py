# Write a lambda function which accepts two numbers and returns multiplication.

Multiplication = lambda num1, num2: num1 * num2

def main():
    no1 = int(input("Enter the first number: "))
    no2 = int(input("Enter the second number: "))
    result = Multiplication(no1, no2)

    print(f"Addition is {result}")
        
if __name__ == "__main__":
    main()