from sqlalchemy.ext.asyncio import AsyncSession
from src.books.models import Book
from sqlmodel import select, desc
from .schemas import BookCreate, BookUpdate
from typing import List, Optional
import uuid

class BookService:
    async def get_all_books(self, session: AsyncSession) -> List[Book]:
        result = await session.execute(select(Book).order_by(desc(Book.created_at)))
        books = result.scalars().all()
        return books

    async def get_book_by_id(self, session: AsyncSession, book_id: uuid.UUID) -> Optional[Book]:
        result = await session.execute(select(Book).where(Book.uid == book_id))
        book = result.scalar_one_or_none()

        return book if book else None
        
    async def create_book(self, session: AsyncSession, book_data: BookCreate) -> Book:
        book_data_dict = book_data.model_dump()
        new_book = Book(**book_data_dict)
        session.add(new_book)
        await session.commit()
        await session.refresh(new_book)
        return new_book

    async def update_book(self, session: AsyncSession, book_id: uuid.UUID, book_data: BookUpdate) -> Optional[Book]:
        book_to_update = await self.get_book_by_id(session, book_id)

        if not book_to_update:
            return None
        
        book_data_dict = book_data.model_dump(exclude_unset=True)

        for key, value in book_data_dict.items():
            setattr(book_to_update, key, value)

        await session.commit()
        await session.refresh(book_to_update)
        return book_to_update

    async def delete_book(self, session: AsyncSession, book_id: uuid.UUID) -> bool:
        book_to_delete = await self.get_book_by_id(session, book_id)

        if not book_to_delete:
            return False
        
        await session.delete(book_to_delete)
        await session.commit()
        return True
