from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
import uuid

class UserCreate(BaseModel):
    username: str = Field(max_length=10)
    email: EmailStr
    password: str = Field(min_length=6)
    first_name: str
    last_name: str


class User(BaseModel):
    uid: uuid.UUID 
    username: str
    email: str
    password_hash: str = Field(exclude=True)
    first_name: str
    last_name: str
    is_verified: bool 
    created_at: datetime
    updated_at: datetime 