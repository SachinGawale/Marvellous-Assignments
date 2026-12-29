# Write a program which accepts N numbers from the user and store it into list. Return maximum number from that list

def Maximum(lst):
    maximum = lst[0]

    for num in lst:
        if num > maximum:
            maximum = num

    return maximum


def main():
    size = int(input("Enter the number of elements: "))
    lst = []

    for i in range(size):
        number = int(input("Enter number: "))
        lst.append(number)

    result = Maximum(lst)

    print("Maximum number is:", result)


if __name__ == "__main__":
    main()