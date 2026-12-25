# Write a program which accepts one number and checks whether it is palindrome or not.

def is_palindrome(num):
    str_num = str(num)
    return str_num == str_num[::-1]

def main(): 
    number = int(input("Enter a number: "))
    if is_palindrome(number):
        print(f"{number} is a palindrome.")
    else:
        print(f"{number} is not a palindrome.")

if __name__ == "__main__":
    main()