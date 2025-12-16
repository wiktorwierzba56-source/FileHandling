# File name to save results
file_name = 'powers.txt'

# Open file in write mode
with open(file_name, 'w', encoding='utf-8') as file:
    # Loop from 1 to 100
    for i in range(1, 101):
        square = i ** 2
        cube = i ** 3
        line = f"{i},{square},{cube}"
        
        # Print to console
        print(line)
        
        # Write to file
        file.write(line + '\n')
