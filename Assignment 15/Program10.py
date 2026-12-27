# Write a lambda function using filter() which accepts list of numbers and returns the count of even numbers.

count = lambda num: num % 2 == 0

def main():
    size = int(input("Enter the number of elements : "))
    lst = []

    for num in range(size):
        number = int(input("Enter the number: "))
        lst.append(number)

    count_even = len(list(filter(count, lst)))
    
    print("Count of even numbers is", count_even)

if __name__ == "__main__":
    main()
