# Program to count vowels, consonants, digits, and special characters

# Input string
text = input("Enter a string: ")

# Initialize counters
vowels = 0
consonants = 0
digits = 0
special_chars = 0

# Define vowels
vowel_set = "aeiouAEIOU"

# Traverse each character
for char in text:
    if char.isdigit():
        digits += 1
    elif char.isalpha():
        if char in vowel_set:
            vowels += 1
        else:
            consonants += 1
    else:
        special_chars += 1

# Display results
print(f"Vowels: {vowels}")
print(f"Consonants: {consonants}")
print(f"Digits: {digits}")
print(f"Special Characters: {special_chars}")
