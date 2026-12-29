# Write a program which which accept name from user and display length of its name

def get_length(str):
    return len(str)

def main():
    name = input("Enter the name : ")
    result = get_length(name)
    print(result)

if __name__ == "__main__":
    main()