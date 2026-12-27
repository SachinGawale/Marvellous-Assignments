# Write a lambda function using filter() which accepts list of numbers and returns list of numbers divisible by both 3 and 5.

divisible_element = lambda num: num % 3 == 0 and num % 5 == 0

def main():
    size = int(input("Enter the number of elements : "))
    lst = []

    for num in range(size):
        number = int(input("Enter the number: "))
        lst.append(number)

    numbers_divisible_byboth = list(filter(divisible_element, lst))
    
    print("Square of each number:", numbers_divisible_byboth)

if __name__ == "__main__":
    main()
