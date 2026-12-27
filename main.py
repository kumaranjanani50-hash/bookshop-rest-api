from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from database import Base, engine, SessionLocal
from models import Book

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Bookshop REST API",
    description="API for scraped bookshop data",
    version="1.0.0"
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {"message": "Bookshop REST API is running"}


@app.get("/books")
def get_books(
    title: str = None,
    category: str = None,
    min_price: float = Query(0, ge=0),
    max_price: float = Query(None, ge=0),
    in_stock: bool = None,
    db: Session = Depends(get_db)
):
    query = db.query(Book)

    if title:
        query = query.filter(Book.title.ilike(f"%{title}%"))

    if category:
        query = query.filter(Book.category.ilike(f"%{category}%"))

    query = query.filter(Book.price >= min_price)

    if max_price is not None:
        query = query.filter(Book.price <= max_price)

    if in_stock is True:
        query = query.filter(Book.stock > 0)

    if in_stock is False:
        query = query.filter(Book.stock == 0)

    return query.all()


@app.get("/books/{book_id}")
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = db.query(Book).filter(Book.id == book_id).first()

    if not book:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )

    return book