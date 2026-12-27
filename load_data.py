import json

from database import Base, engine, SessionLocal
from models import Book

Base.metadata.create_all(bind=engine)

with open("data/books.json", "r", encoding="utf-8") as file:
    books = json.load(file)

db = SessionLocal()

try:
    db.query(Book).delete()

    for item in books:
        book = Book(**item)
        db.add(book)

    db.commit()

    print("Books loaded successfully!")

finally:
    db.close()