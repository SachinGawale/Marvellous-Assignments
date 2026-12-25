# Write a program which accepts two numbers and prints addition, subtraction, multiplication, and division.

def calculator(num1, num2):
    addition = num1 + num2
    subtraction = num1 - num2
    multiplication = num1 * num2        
    division = num1 / num2
    return addition, subtraction, multiplication, division

def main():
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
        
    addition, subtraction, multiplication, division = calculator(num1, num2)
        
    print(f"Addition: {addition}")
    print(f"Subtraction: {subtraction}")
    print(f"Multiplication: {multiplication}")
    print(f"Division: {division}")

if __name__ == "__main__":
    main()