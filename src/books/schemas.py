from pydantic import BaseModel
from typing import List, Optional

class Book(BaseModel):
    id: str
    title: str
    authors: List[str]
    year: int
    rating: Optional[float] = None

class BookUpdate(BaseModel):
    title: Optional[str] = None
    authors: Optional[List[str]] = None
    rating: Optional[float] = None