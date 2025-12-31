
# Program to check if a character is an alphabet or not

# Input from user
char = input("Enter a character: ")

# Check if the input is a single character
if len(char) == 1:
    if char.isalpha():
        print(f"'{char}' is an alphabet.")
    else:
        print(f"'{char}' is NOT an alphabet.")
else:
    print("Please enter only a single character.")