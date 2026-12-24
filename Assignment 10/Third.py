"""
Write a program which accepts one number and prints factorial of that number.
"""

def Factorial(num):
    if num < 0:
        return "Factorial is not defined for negative numbers."
    elif num == 0 or num == 1:
        return 1
    else:
        fact = 1
        for i in range(2, num + 1):
            fact *= i
        return fact

def main():
    number = int(input("Enter a number: "))
    result = Factorial(number)
    print(f"Factorial of {number} is: {result}")
   
