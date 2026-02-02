from fastapi import APIRouter, Depends, status
from sqlmodel.ext.asyncio.session import AsyncSession
from src.auth.schemas import UserCreate, User
from src.auth.service import UserService
from src.db.main import get_session
from fastapi.exceptions import HTTPException


auth_router = APIRouter()
user_service = UserService()

@auth_router.get("/login")
async def login():
    return {"message": "Login endpoint"}


@auth_router.post("/signup", status_code=status.HTTP_201_CREATED, response_model=User)
async def signup(user_data: UserCreate, session: AsyncSession = Depends(get_session)):
    email = user_data.email

    user_exists = await user_service.user_exists_by_email(email, session=session)
    if user_exists:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="User with this email already exists")

    user = await user_service.create_user(user_data, session=session)
    return user