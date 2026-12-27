# Write a lambda function using filter() which accepts list of numbers and returns a list of even number.

even = lambda num: num % 2 == 0

def main():
    size = int(input("Enter the number of elements : "))
    lst = []
    even_numbers = []

    for num in range(size):
        number = int(input("Enter the number: "))
        lst.append(number)

    even_numbers = list(filter(even, lst))
    
    print("Square of each number:", even_numbers)

if __name__ == "__main__":
    main()
