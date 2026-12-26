# Write a lambda function which accepts three numbers and returns largest number.

largest_number = lambda num1, num2, num3: num1 if num1 > num2 and num1 > num3 else (num2 if num2 > num3 else num3)

def main():
    no1 = int(input("Enter the first number: "))
    no2 = int(input("Enter the second number: "))
    no3 = int(input("Enter the third number: "))
    result = largest_number(no1, no2, no3)

    print(f"Largest number is {result}")
        
if __name__ == "__main__":
    main()