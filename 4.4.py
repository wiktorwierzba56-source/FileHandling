file_name = 'it_company.csv'

with open(file_name, 'r') as file:
    while True:
        # read and print next five lines
        lines = []
        for _ in range(5):
            line = file.readline()
            if not line:
                break
            lines.append(line)

        # if no more lines, stop the program
        if not lines:
            break

        for line in lines:
            print(line, end='')

        input("\nPress Enter key...")

