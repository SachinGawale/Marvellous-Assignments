"""
Write a program which contains one function ChkGreater() that accepts two numbers and prints greater number on console.
"""

def ChkGreater(num1, num2):
    if num1 > num2:
        print(num1)
    else:
        print(num2) 


def main():
    print("Enter first number:")
    value1 = int(input())
    
    print("Enter second number:")
    value2 = int(input())
    
    ChkGreater(value1, value2)

if __name__ == "__main__":
    main()