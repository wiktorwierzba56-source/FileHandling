import csv

# Mapping genre to output filename
genre_files = {
    'Fantasy': 'books_fantasy.txt',
    'Historical': 'books_historical.txt',
    'Romance': 'books_romance.txt',
    'Classic': 'books_classic.txt'
}

def write_book_to_file(book, filename):
    """Writes a single book record to the given file."""
    with open(filename, 'a', encoding='utf-8') as f:
        f.write(f"{book['Title']},{book['Author']},{book['Genre']},{book['Year']}\n")

def process_books(input_csv):
    """Reads the CSV file and writes books to corresponding genre files."""
    with open(input_csv, 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            genre = row['Genre']
            if genre in genre_files:
                write_book_to_file(row, genre_files[genre])

# Main program
process_books('books.csv')
print("Books have been saved to their corresponding genre files.")
