# Program to count lines, characters, and words in a text file

# Ask user for file name
file_name = input("Enter file name: ")

try:
    # Open the file in read mode
    with open(file_name, 'r', encoding='utf-8') as file:
        lines = file.readlines()  # read all lines

    # Calculate number of lines
    num_lines = len(lines)

    # Calculate number of characters
    num_chars = sum(len(line) for line in lines)

    # Calculate number of words
    num_words = sum(len(line.split()) for line in lines)

    # Print results
    print(f"\nFile name: {file_name}")
    print(f"Number of lines: {num_lines}")
    print(f"Number of characters: {num_chars}")
    print(f"Number of words: {num_words}")

except FileNotFoundError:
    print(f"Error: The file '{file_name}' does not exist.")
