# Write a program which accepts one number and prints binary equivalent.

def print_binary(num):
    num = int(num)
    if num < 0:
        print("Please enter a non-negative integer.")
        return
    binary = bin(num).replace("0b", "")
    print(f"The binary equivalent of {num} is: {binary}")

def main():
    number = input("Enter a non-negative integer: ")
    print_binary(number)

if __name__ == "__main__":
    main()