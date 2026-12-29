# Write a program which accepts N numbers from the user and store it into list. Accept one another number from user and return 
# frequency of that number from the list

def Frequency(lst, num):
    count = 0

    for i in lst:
        if i == num:
            count = count + 1

    return count


def main():
    size = int(input("Enter the number of elements: "))
    lst = []

    for i in range(size):
        number = int(input("Enter the number: "))
        lst.append(number)

    search = int(input("Enter the number to search: "))

    result = Frequency(lst, search)

    print("Frequency is:", result)


if __name__ == "__main__":
    main()