# Write a program which accepts N numbers from the user and store it into list. 
# Return addition of all prime numbers from that list. Main python file accepts N numbers from user and
# pass each number to ChkPrime() function which is a part of our user defined module named as MarvellousNum
# Name of the function from python file should be ListPrime()

import MarvellousNum

def ListPrime(lst):
    sum = 0

    for i in lst:
        if MarvellousNum.ChkPrime(i):
            sum = sum + i

    return sum


def main():
    size = int(input("Enter the number of elements: "))
    lst = []

    for i in range(size):
        number = int(input("Enter the number: "))
        lst.append(number)

    result = ListPrime(lst)

    print("Addition of prime numbers:", result)


if __name__ == "__main__":
    main()