# Write a program which accepts number from user and return addition of its factor

def SumFactor(num):
    sum = 0

    for i in range(1, num + 1):
        if num % i == 0:
            sum = sum + i

    return sum

def main():
    number = int(input("Enter the number: "))

    result = SumFactor(number)

    print("Addition of factors is:", result)

if __name__ == "__main__":
    main()