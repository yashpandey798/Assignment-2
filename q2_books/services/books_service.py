import csv
import requests

API_URL = "https://anapioficeandfire.com/api/books"

def fetch_all_books():
    response = requests.get(API_URL, params={"pageSize": 50})
    response.raise_for_status()
    return response.json()

def build_books_dict(raw_books):
    books_dict = {}
    for book in raw_books:
        name = book.get("name", "Unknown")
        pages = book.get("numberOfPages", 0)
        date = book.get("released", "Unknown")
        isbn = book.get("isbn", "Unknown")
        publisher = book.get("publisher", "Unknown")
        books_dict[name] = [pages, date, isbn, publisher]
    return books_dict

def write_to_csv(books_dict, filename="books_output.csv"):
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Book Name", "Pages", "Date of Release", "ISBN", "Publisher"])
        for name, details in books_dict.items():
            writer.writerow([name] + details)
    return filename

def get_books_data():
    raw = fetch_all_books()
    books_dict = build_books_dict(raw)
    filename = write_to_csv(books_dict)
    return books_dict, filename