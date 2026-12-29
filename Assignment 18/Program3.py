# Write a program which accepts N numbers from the user and store it into list. Return minimum number from that list

def Minimum(lst):
    maximum = lst[0]

    for num in lst:
        if num < maximum:
            maximum = num

    return maximum


def main():
    size = int(input("Enter the number of elements: "))
    lst = []

    for i in range(size):
        number = int(input("Enter number: "))
        lst.append(number)

    result = Minimum(lst)

    print("Maximum number is:", result)


if __name__ == "__main__":
    main()