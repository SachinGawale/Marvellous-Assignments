# Write a program which accpets one number and prints that many numbers in reverse order.

def reverse_numbers(n):
    for i in range(n, 0, -1):
        print(i)    

def main():
    num = int(input("Enter a number: "))
    reverse_numbers(num)

if __name__ == "__main__":
    main()

