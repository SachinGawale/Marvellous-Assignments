# Write a program which accepts number from user and check whether the number is prime or not

def CheckPrime(num):
    if num <= 1:
        return False

    for i in range(2, num):
        if num % i == 0:
            return False

    return True


def main():
    number = int(input("Enter the number: "))

    result = CheckPrime(number)

    if result == True:
        print("Number is Prime")
    else:
        print("Number is Not Prime")


if __name__ == "__main__":
    main()