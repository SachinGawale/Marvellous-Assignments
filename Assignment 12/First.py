# Write a program which accepts one character from the user and checks whether it is a vowel or consonant.

def check_character(char):
    vowels = 'aeiouAEIOU'
    if char.isalpha() and len(char) == 1:
        if char in vowels:
            return f"{char} is a vowel."
        else:
            return f"{char} is a consonant."
    else:
        return "Please enter a single alphabetic character."

def main():
        user_input = input("Enter a single character: ")
        result = check_character(user_input)
        print(result)       

if __name__ == "__main__":
    main()