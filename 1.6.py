###
# Reads the entire contents of a file
#
def read_from_file(name):
    with open(name, 'r') as file:
        content = file.read()
    return content

# czyta cały plik
file_content = read_from_file('countries.txt')

# dzieli zawartość pliku na linie i zapisuje je w tablicy
file_lines = file_content.splitlines()

# sortuje tablicę alfabetycznie
file_lines = sorted(file_lines)

for line in file_lines:
    print(line)
