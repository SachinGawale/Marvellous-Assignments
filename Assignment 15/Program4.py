# Write a lambda function using reduce() which accepts list of numbers and returns addition of all elements.
from functools import reduce

sum_of_numbers = lambda num1, num2: num1 + num2

def main():
    size = int(input("Enter the number of elements : "))
    lst = []

    for num in range(size):
        number = int(input("Enter the number: "))
        lst.append(number)

    Overall_sum = reduce(sum_of_numbers, lst)

    print("Square of each number:", Overall_sum)

if __name__ == "__main__":
    main()
