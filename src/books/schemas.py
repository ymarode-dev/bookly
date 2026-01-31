from pydantic import BaseModel
from typing import List, Optional
import uuid
from datetime import datetime

class Book(BaseModel):
    uid: uuid.UUID
    title: str
    authors: str
    year: int
    page_count: int
    language: str
    rating: Optional[float] = None
    created_at: datetime
    updated_at: datetime


class BookCreate(BaseModel):
    title: str
    authors: str
    year: int
    page_count: int
    language: str
    rating: Optional[float] = None

class BookUpdate(BaseModel):
    title: Optional[str] = None
    authors: Optional[str] = None
    rating: Optional[float] = None