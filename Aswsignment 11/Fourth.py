# Write a program which accepts one number and prints reverse of that number.

def reverse_number(num):
    reversed_num = str(num)[::-1]
    return int(reversed_num)

def main():
    number = int(input("Enter a number: "))
    
    reversed_num = reverse_number(number)

    print(f"The reverse of {number} is {reversed_num}")

if __name__ == "__main__":
    main()  