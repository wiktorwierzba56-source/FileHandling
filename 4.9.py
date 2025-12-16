import csv

print("GRAPHIC DESIGNERS")
print("=================")

with open('it_company.csv', 'r', encoding='utf-8') as file:
    reader = csv.DictReader(file)  # use DictReader to access columns by name
    
    for row in reader:
        if row['Job Title'] == 'Graphic Designer':
            # Print in the format: First Name Last Name,Email
            print(f"{row['First Name']} {row['Last Name']},{row['Email']}")
