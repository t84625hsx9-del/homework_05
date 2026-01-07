from fastapi import FastAPI, Request, APIRouter, HTTPException
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from typing import List, Optional
from api.items import router as items_router


app = FastAPI()

# Инициализация шаблонов
templates = Jinja2Templates(directory="templates")

# --- ОБЫЧНЫЕ ПРЕДСТАВЛЕНИЯ (HTML) ---

@app.get("/")
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/about/")
async def about(request: Request):
    return templates.TemplateResponse("about.html", {"request": request})


# --- API ПРЕДСТАВЛЕНИЯ (JSON) ---

# Модель данных для сущности "Книга"
class Book(BaseModel):
    id: int
    title: str
    author: str
    year: int

# Имитация базы данных
db_books = [
    {"id": 1, "title": "1984", "author": "Джордж Оруэлл", "year": 1949},
    {"id": 2, "title": "Мастер и Маргарита", "author": "Михаил Булгаков", "year": 1967}
]

# Создаем вложенный роутер для книг
books_router = APIRouter(prefix="/books", tags=["Books"])

@books_router.get("/", response_model=List[Book])
async def get_all_books():
    """Чтение списка всех книг"""
    return db_books

@books_router.get("/{book_id}", response_model=Book)
async def get_book(book_id: int):
    """Чтение одной книги по ID"""
    book = next((b for b in db_books if b["id"] == book_id), None)
    if not book:
        raise HTTPException(status_code=404, detail="Книга не найдена")
    return book

@books_router.post("/", response_model=Book)
async def create_book(book: Book):
    """Создание новой книги"""
    db_books.append(book.dict())
    return book

# Создаем главный API роутер и подключаем к нему книги и товары
api_router = APIRouter(prefix="/api")
api_router.include_router(books_router)
api_router.include_router(items_router)  # Подключаем items_router

# Подключаем API роутер к основному приложению
app.include_router(api_router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)