"""
Write a program which accepts one number from user and prints the square of that number.
"""

def Square(No):
    Ans = No * No
    return Ans

def main():
    print("Enter number : ")
    Value = int(input())

    Ret = Square(Value)

    print("Square of {} is {}".format(Value,Ret))

if __name__ == "__main__":
    main()