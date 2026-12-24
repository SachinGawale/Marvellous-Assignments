"""
Write a program which accepts one number and printas all even numbers till that number
"""

def DisplayEven(No):
    for i in range(1, No + 1):
        if i % 2 == 0:
            print(i)

def main():
    print("Enter a number")
    Value = int(input())

    DisplayEven(Value)

if __name__ == "__main__":
    main()