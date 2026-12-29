# Write a program which accepts N numbers from the user and store it into list. Return addition of all elements from that list

def Addition(lst):
    total = 0

    for num in lst:
        total = total + num

    return total


def main():
    size = int(input("Enter the number of elements: "))
    lst = []

    for i in range(size):
        number = int(input("Enter number: "))
        lst.append(number)

    result = Addition(lst)

    print("Addition of all elements:", result)


if __name__ == "__main__":
    main()