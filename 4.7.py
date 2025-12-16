import re

# Read text from the keyboard
text = input("Enter some text: ")

# Define a pattern to match vowels (both lowercase and uppercase)
vowel_pattern = r'[aeiouAEIOU]'

# Find all vowels in the text
vowels = re.findall(vowel_pattern, text)

# Count the number of vowels
num_vowels = len(vowels)

# Print the result
print(f"Number of vowels: {num_vowels}")
