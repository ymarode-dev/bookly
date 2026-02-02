from fastapi import FastAPI
from src.books.routes import book_router
from src.auth.routes import auth_router
from contextlib import asynccontextmanager
from src.db.main import init_db

version = 'v1'

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    print("Starting up...")
    yield
    print("Shutting down...")

app = FastAPI(
    version=version,
    title="Bookly",
    description="A simple book management API",
    lifespan=lifespan
)

app.include_router(book_router, prefix=f"/api/{version}/books", tags=["Books"])
app.include_router(auth_router, prefix=f"/api/{version}/auth", tags=["Authentication"])

@app.get("/")
async def read_root() -> dict:
    return {"msg": "Hello World"}