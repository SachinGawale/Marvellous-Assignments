# Write a program which accepts number and display below pattern:
"""
1   2   3   4   5 
1   2   3   4   5 
1   2   3   4   5 
1   2   3   4   5 
1   2   3   4   5 
"""

def Display(num):
    for i in range(num):
        for j in range(1, num + 1):
            print(j, end="   ")
        print()


def main():
    number = int(input("Enter the number: "))
    Display(number)


if __name__ == "__main__":
    main()