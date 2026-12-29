# Write a program which accepts number and display below pattern:
"""
*   *   *   *   *
*   *   *   *   
*   *   *   
*   *   
*   
"""

def Display(num):
    for i in range(num, 0, -1):
        for j in range(i):
            print("*", end="   ")
        print()

def main():
    number = int(input("Enter the number: "))
    Display(number)

if __name__ == "__main__":
    main()