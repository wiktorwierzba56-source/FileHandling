import re

# Open and read the file
with open('files.txt', 'r', encoding='utf-8') as file:
    file_names = file.readlines()

# Pattern to match file names with exactly 4-character extensions
pattern = r'.*\.\w{4}$'

# Check each file name and print if it matches
for name in file_names:
    name = name.strip()  # remove newline characters
    if re.match(pattern, name):
        print(name)
