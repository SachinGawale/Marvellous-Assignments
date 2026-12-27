# Write a lambda function using reduce() which accepts list of numbers and returns the product of all elements.

from functools import reduce

multiplied_element = lambda num1, num2: num1 * num2 

def main():
    size = int(input("Enter the number of elements : "))
    lst = []

    for num in range(size):
        number = int(input("Enter the number: "))
        lst.append(number)

    numbers_divisible_byboth = reduce(multiplied_element, lst)
    
    print("Multiplication of all numbers is", numbers_divisible_byboth)

if __name__ == "__main__":
    main()
