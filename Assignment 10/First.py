"""
Write a program which accepts one number and prints multiplication table of that number.
"""

def MultiplicationTable(No):
    for i in range(1, 11):
        print(f"{No} x {i} = {No * i}") 


def main():
    print("Enter a number:")
    value = int(input())
    MultiplicationTable(value)  


if __name__ == "__main__":
    main()
