from .models import User
from .schemas import UserCreate
from .utils import generate_password_hash
from sqlalchemy.ext.asyncio import AsyncSession
from sqlmodel import select
from typing import Optional

class UserService:
    async def get_user_by_email(self, email: str, session: AsyncSession) -> Optional[User]:
        statement = select(User).where(User.email == email)
        result = await session.execute(statement)
        user = result.scalar_one_or_none()
        return user if user else None
    
    async def user_exists_by_email(self, email: str, session: AsyncSession) -> bool:
        user = await self.get_user_by_email(email, session)
        return user is not None
    

    async def create_user(self, user_data: UserCreate, session: AsyncSession) -> User:
        user_data_dict = user_data.model_dump()
        user_data_dict["password_hash"] = generate_password_hash(user_data_dict.pop("password"))
        new_user = User(**user_data_dict)
        session.add(new_user)
        await session.commit()
        await session.refresh(new_user)
        return new_user