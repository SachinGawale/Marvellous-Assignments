# Write a lambda function which accepts one number and returns true if number is odd.

isOdd_number = lambda number:  number % 2 != 0

def main():
    num = int(input("Enter the number: "))
    result = isOdd_number(num)

    if (result):
        print(True)
    else:
        print(False)
        
if __name__ == "__main__":
    main()