from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session,joinedload
from src.dependencies import get_db
from src.models.books import Book
from src.schemas.books import BookCreate, BookRead,BookUpdate
router = APIRouter(prefix="/books", tags=["books"])
@router.get("/", response_model=list[BookRead])
def read_books(db: Session = Depends(get_db)):
    return db.query(Book).options(joinedload(Book.users)).all()
@router.get("/{book_id}", response_model=BookRead)
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = db.query(Book).options(joinedload(Book.users)).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book
@router.post("/")
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    db_book = Book(**book.model_dump())
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book
@router.delete("/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    db.delete(book)
    db.commit()
    return {"message": f"Book {book_id} deleted"}
@router.patch("/{book_id}",response_model=BookRead)
def update_book(book_id: int,book_update:BookUpdate, db: Session = Depends(get_db)):
    book = db.query(Book).options(joinedload(Book.users)).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    update_data = book_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(book, key, value)
    db.commit()
    db.refresh(book)
    return book
