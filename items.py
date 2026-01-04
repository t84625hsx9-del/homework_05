from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/items", tags=["Items"])

class Item(BaseModel):
    id: int
    name: str
    price: float

# Временная "база данных"
items_db = [
    {"id": 1, "name": "Ноутбук", "price": 999.99},
    {"id": 2, "name": "Смартфон", "price": 499.00},
]

@router.get("/")
def get_items():
    return items_db

@router.get("/{item_id}")
def get_item(item_id: int):
    item = next((i for i in items_db if i["id"] == item_id), None)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

@router.post("/")
def create_item(item: Item):
    items_db.append(item.dict())
    return item