# Write a lambda function which accepts one number and returns true if number is divisible by 5.

is_divisible_by_5 = lambda number: number % 5 == 0

def main():
    num = int(input("Enter the number: "))
    result = is_divisible_by_5(num)

    if (result):
        print(True)
    else:
        print(False)
        
if __name__ == "__main__":
    main()