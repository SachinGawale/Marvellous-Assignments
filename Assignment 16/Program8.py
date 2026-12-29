# Write a program which accept number from the user and print that number of "*" on screen.

def Display(num):
    for i in range(num):
        print("*", end=" ")

def main():
    number = int(input("Enter the number: "))
    Display(number)

if __name__ == "__main__":
    main()