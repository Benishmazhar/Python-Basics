
# Program: Check whether an alphabet is a vowel or consonant

letter = input("Enter a single alphabet: ").lower()

if len(letter) != 1 or not letter.isalpha():
    print("Invalid input. Please enter a single alphabet.")
elif letter in "aeiou":
    print("The alphabet is a Vowel.")
else:
    print("The alphabet is a Consonant.")
