from sqlmodel import create_engine, SQLModel
from sqlalchemy.ext.asyncio import AsyncEngine
from sqlalchemy.ext.asyncio.session import AsyncSession
from sqlalchemy.orm import sessionmaker
from src.config import settings

engine = AsyncEngine(
    create_engine(
        settings.DATABASE_URL, echo=True, future=True
    )
)


async def init_db() -> None:
    async with engine.begin() as conn:
        from src.books.models import Book 
        await conn.run_sync(SQLModel.metadata.create_all)


async def get_session() -> AsyncSession:
    session = sessionmaker(
        bind=engine,
        class_=AsyncSession,
        expire_on_commit=False
    )

    async with session() as sess:
        yield sess