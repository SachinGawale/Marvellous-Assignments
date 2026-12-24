"""
Write a program which accepts one number and prints sum of first n natural numbers.
"""

def SumOfN(n):
    sum = 0
    for i in range(1, n + 1):
        sum += i
    return sum


def main():
    print("Enter a number:")
    value = int(input())
    result = SumOfN(value)
    print(f"Sum of first {value} natural numbers is: {result}")


if __name__ == "__main__":
    main()
