"""
Write a program which accepts one number and checks whether it is divisible by 3 and 5.
"""

def CheckDivisible(num):
    if num % 3 == 0 and num % 5 == 0:
        print(f"{num} is divisible by both 3 and 5.")
    else:
        print(f"{num} is not divisible by both 3 and 5.")   


def main():
    number = int(input("Enter a number: "))
    CheckDivisible(number)  


if __name__ == "__main__":
    main()