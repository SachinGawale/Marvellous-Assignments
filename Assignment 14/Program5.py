# Write a lambda function which accepts one number and returns true if number is even.

isEven_number = lambda number:  number % 2 == 0

def main():
    num = int(input("Enter the number: "))
    result = isEven_number(num)

    if (result):
        print(True)
    else:
        print(False)

if __name__ == "__main__":
    main()