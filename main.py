from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

app = FastAPI(
    title="Test API",
    description="Oddiy test uchun FastAPI loyihasi",
    version="1.0.0"
)

# Ma'lumotlar modeli
class Item(BaseModel):
    id: Optional[int] = None
    name: str
    description: Optional[str] = None
    price: float
    created_at: Optional[str] = None

# Vaqtinchalik ma'lumotlar bazasi (xotira)
items_db = []
item_id_counter = 1


@app.get("/")
def read_root():
    """Asosiy sahifa"""
    return {
        "message": "FastAPI Test loyihasiga xush kelibsiz!",
        "endpoints": {
            "GET /": "Asosiy sahifa",
            "GET /items": "Barcha elementlarni olish",
            "GET /items/{item_id}": "Bitta elementni olish",
            "POST /items": "Yangi element qo'shish",
            "PUT /items/{item_id}": "Elementni yangilash",
            "DELETE /items/{item_id}": "Elementni o'chirish",
            "GET /health": "Server holatini tekshirish"
        }
    }


@app.get("/health")
def health_check():
    """Server holatini tekshirish"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    }


@app.get("/items", response_model=List[Item])
def get_items():
    """Barcha elementlarni olish"""
    return items_db


@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int):
    """ID bo'yicha bitta elementni olish"""
    for item in items_db:
        if item["id"] == item_id:
            return item
    raise HTTPException(status_code=404, detail="Element topilmadi")


@app.post("/items", response_model=Item, status_code=201)
def create_item(item: Item):
    """Yangi element yaratish"""
    global item_id_counter

    new_item = {
        "id": item_id_counter,
        "name": item.name,
        "description": item.description,
        "price": item.price,
        "created_at": datetime.now().isoformat()
    }

    items_db.append(new_item)
    item_id_counter += 1

    return new_item


@app.put("/items/{item_id}", response_model=Item)
def update_item(item_id: int, item: Item):
    """Mavjud elementni yangilash"""
    for idx, db_item in enumerate(items_db):
        if db_item["id"] == item_id:
            updated_item = {
                "id": item_id,
                "name": item.name,
                "description": item.description,
                "price": item.price,
                "created_at": db_item["created_at"]
            }
            items_db[idx] = updated_item
            return updated_item

    raise HTTPException(status_code=404, detail="Element topilmadi")


@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    """Elementni o'chirish"""
    for idx, item in enumerate(items_db):
        if item["id"] == item_id:
            deleted_item = items_db.pop(idx)
            return {
                "message": "Element o'chirildi",
                "deleted_item": deleted_item
            }

    raise HTTPException(status_code=404, detail="Element topilmadi")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
