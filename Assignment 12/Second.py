"""
Write a program which accepts one number and prints its factor.
"""

def print_factors(n):
    print(f"Factors of {n} are:")
    for i in range(1, n + 1):
        if n % i == 0:
            print(i, end=" ")

def main():
    number = int(input("Enter a number: "))
    print_factors(number)

if __name__ == "__main__":
    main()