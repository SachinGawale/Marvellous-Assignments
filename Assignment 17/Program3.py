# Write a program which accepts number from user and return its factorial

def Factorial(num):
    fact = 1

    for i in range(1, num + 1):
        fact = fact * i

    return fact

def main():
    number = int(input("Enter the number: "))

    result = Factorial(number)

    print("Factorial is:", result)

if __name__ == "__main__":
    main()