# Write a lambda function using map() which accepts list of numbers and returns a list of square of each number.

square_of_numbers = lambda num: num ** 2

def main():
    size = int(input("Enter the number of elements : "))
    lst = []
    square = []

    for num in range(size):
        number = int(input("Enter the number: "))
        lst.append(number)

    square = list(map(square_of_numbers, lst))
    print("Square of each number:", square)

if __name__ == "__main__":
    main()
