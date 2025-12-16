# Reads the entire contents of a file
def read_from_file(name):
    with open(name, 'r') as file:
        content = file.read()
    return content

# reads the entire file and splits it into lines
file_content = read_from_file('pets.txt')
file_lines = file_content.splitlines()

# prints the text and counts words
total_words = 0

for line in file_lines:
    print(line)
    words = line.split()
    total_words += len(words)

print("Number of words:", total_words)
