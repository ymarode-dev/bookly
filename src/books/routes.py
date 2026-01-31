from fastapi import APIRouter,status
from fastapi.exceptions import HTTPException
from typing import List
from src.books.schemas import Book, BookUpdate
from src.books.books_data import books

book_router = APIRouter()

@book_router.get("/", response_model=List[Book])
async def get_books() -> List[Book]:
    return books

@book_router.get("/{book_id}")
async def get_book(book_id: str) -> dict:
    for book in books:
        if book["id"] == book_id:
            return {"book": book}
    
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")

@book_router.post("/", status_code=status.HTTP_201_CREATED)
async def create_book(book: Book) -> dict:
    books.append(book.model_dump())
    return {
        "msg": "success",
        "book": book.model_dump()
    }

@book_router.patch("/{book_id}")
async def update_book(book_id: str, book: BookUpdate) -> dict:
    for existing_book in books:
        if existing_book["id"] == book_id:
            update_data = book.model_dump(exclude_unset=True) #IMPORTANT
            existing_book.update(update_data)
            return {"msg": "Book updated", "book": existing_book}
        
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")


@book_router.delete("/{book_id}")
async def delete_book(book_id: str) -> dict:
    for existing_book in books:
        if existing_book["id"] == book_id:
            books.remove(existing_book)
            return {"msg": "Book deleted"}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")