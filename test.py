from dbhelper import DbHelper
from book import Book

db = DbHelper()

m = db.get_all_books()

books = db.get_all_books()

for book in books:
    print(book)