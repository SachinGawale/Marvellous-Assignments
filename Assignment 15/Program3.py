# Write a lambda function using filter() which accepts list of numbers and returns a list of odd number.

odd = lambda num: num % 2 != 0

def main():
    size = int(input("Enter the number of elements : "))
    lst = []
    odd_numbers = []

    for num in range(size):
        number = int(input("Enter the number: "))
        lst.append(number)

    odd_numbers = list(filter(odd, lst))
    print("Square of each number:", odd_numbers)

if __name__ == "__main__":
    main()
