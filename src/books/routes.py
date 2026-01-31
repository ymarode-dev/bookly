from fastapi import APIRouter, status, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi.exceptions import HTTPException
from typing import List
from src.books.schemas import Book, BookCreate, BookUpdate
from src.db.main import get_session
from src.books.service import BookService
import uuid


book_router = APIRouter()
book_service = BookService()

@book_router.get("/", response_model=List[Book])
async def get_books(session: AsyncSession = Depends(get_session)) -> List[Book]:
    return await book_service.get_all_books(session)

@book_router.get("/{book_id}")
async def get_book(book_id: uuid.UUID, session: AsyncSession = Depends(get_session)) -> dict:
    book = await book_service.get_book_by_id(session, book_id)
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    return {"book": book.model_dump()}

@book_router.post("/", status_code=status.HTTP_201_CREATED)
async def create_book(book: BookCreate, session: AsyncSession = Depends(get_session)) -> dict:
    new_book = await book_service.create_book(session, book)
    return {
        "msg": "success",
        "book": new_book.model_dump()
    }

@book_router.patch("/{book_id}")
async def update_book(book_id: uuid.UUID, book: BookUpdate, session: AsyncSession = Depends(get_session)) -> dict:
    updated_book = await book_service.update_book(session, book_id, book)
    if not updated_book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    return {"msg": "Book updated", "book": updated_book.model_dump()}   

@book_router.delete("/{book_id}")
async def delete_book(book_id: uuid.UUID, session: AsyncSession = Depends(get_session)) -> dict:
    is_deleted = await book_service.delete_book(session, book_id)
    if not is_deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    return {"msg": "Book deleted"}