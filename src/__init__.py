from fastapi import FastAPI
from src.books.routes import book_router

version = 'v1'

app = FastAPI(
    version=version,
    title="Bookly",
    description="A simple book management API",
    
)

app.include_router(book_router, prefix=f"/api/{version}/books", tags=["Books"])


@app.get("/")
async def read_root() -> dict:
    return {"msg": "Hello World"}