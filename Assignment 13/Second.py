# Write a program which accepts radius of a circle and prints area of circle.

def calculate_area(radius, pi=3.14159):
    area = pi * (radius ** 2)
    return area

def main():
    radius = float(input("Enter the radius of the circle: "))
    area = calculate_area(radius)
    print(f"The area of the circle with radius {radius} is: {area}")    

if __name__ == "__main__":
    main()