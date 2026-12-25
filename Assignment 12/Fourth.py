# Write a program which accepts one number and prints that many numbers starting from 1.

def print_numbers(n):
    for i in range(1, n + 1):
        print(i)

def main():
    number = int(input("Enter a number: "))
    print_numbers(number)   

if __name__ == "__main__":
    main()