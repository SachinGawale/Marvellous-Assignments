# Write a lambda function using reduce() which accepts list of numbers and returns the minimum element.
from functools import reduce

max_element = lambda num1, num2: num1 if num1 < num2 else num2

def main():
    size = int(input("Enter the number of elements : "))
    lst = []

    for num in range(size):
        number = int(input("Enter the number: "))
        lst.append(number)

    maximum_number = reduce(max_element, lst)
    
    print("Square of each number:", maximum_number)

if __name__ == "__main__":
    main()
