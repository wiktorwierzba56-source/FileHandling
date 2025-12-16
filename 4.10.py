import csv

# Open the CSV file
with open('clothing.csv', 'r', encoding='utf-8') as file:
    reader = csv.DictReader(file)  # use DictReader to access columns by header
    
    print("Products with Price < 60 and Stock < 40:")
    print("=======================================")
    
    for row in reader:
        price = float(row['Price'])
        stock = int(row['Stock_Quantity'])
        
        if price < 60 and stock < 40:
            print(f"{row['Product_Name']}, {row['Category']}, {row['Size']}, {row['Color']}, ${price}, Stock: {stock}")
