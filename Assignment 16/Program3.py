# Write a program which contains one function named as Add() which accepts two numbers from user and retuyrn adddition of that two number

def Add(num1, num2):
    return num1 + num2

def main():
    number1 = int(input("Enter first number : "))
    number2 = int(input("Enter second number : "))
    result = Add(number1, number2)

    print("Addition of two numbers is : ", result)

if __name__ == "__main__":
    main()