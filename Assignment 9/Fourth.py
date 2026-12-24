"""
Write a program which accepts one number and prints the cube of that number
"""

def Cube(num):
    return num * num * num      


def main():
    print("Enter number:")
    value = int(input())
    
    ret = Cube(value)
    
    print("Cube of number is:",ret) 


if __name__ == "__main__":
    main()