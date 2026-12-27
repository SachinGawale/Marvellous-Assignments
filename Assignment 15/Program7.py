# Write a lambda function using filter() which accepts list of strings and returns list of strings having length greater than 5.

strings = lambda str: len(str) > 5

def main():
    size = int(input("Enter the number of strings you want to store: "))
    lst = []

    for num in range(size):
        str = input("Enter the strings: ")
        lst.append(str)

    string_greater_than_5 = list(filter(strings, lst))
    
    print("Strings having length greater than 5:", string_greater_than_5)

if __name__ == "__main__":
    main()
