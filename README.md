# FastAPI Test Loyihasi

Bu oddiy test uchun yaratilgan FastAPI loyihasi. CRUD operatsiyalarini sinab ko'rish uchun mo'ljallangan.

## O'rnatish

### 1. Python virtual muhitini yaratish

```bash
python -m venv venv
```

### 2. Virtual muhitni faollashtirish

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 3. Kerakli kutubxonalarni o'rnatish

```bash
pip install -r requirements.txt
```

## Ishga tushirish

Serverni ishga tushirish uchun:

```bash
uvicorn main:app --reload
```

yoki

```bash
python main.py
```

Server ishga tushgach, quyidagi manzilda ochiladi:
- API: http://localhost:8000
- Swagger dokumentatsiya: http://localhost:8000/docs
- ReDoc dokumentatsiya: http://localhost:8000/redoc

## API Endpoints

### 1. Asosiy sahifa
```
GET /
```
Barcha mavjud endpointlar ro'yxatini qaytaradi.

### 2. Server holatini tekshirish
```
GET /health
```
Server ishlayotganligini va joriy vaqtni qaytaradi.

### 3. Barcha elementlarni olish
```
GET /items
```

### 4. Bitta elementni olish
```
GET /items/{item_id}
```

### 5. Yangi element qo'shish
```
POST /items
Content-Type: application/json

{
  "name": "Mahsulot nomi",
  "description": "Mahsulot tavsifi",
  "price": 100.50
}
```

### 6. Elementni yangilash
```
PUT /items/{item_id}
Content-Type: application/json

{
  "name": "Yangi nom",
  "description": "Yangi tavsif",
  "price": 150.00
}
```

### 7. Elementni o'chirish
```
DELETE /items/{item_id}
```

## Test qilish misollari

### cURL bilan test qilish:

**Element qo'shish:**
```bash
curl -X POST "http://localhost:8000/items" -H "Content-Type: application/json" -d "{\"name\":\"Kitob\",\"description\":\"Dasturlash kitobi\",\"price\":50000}"
```

**Barcha elementlarni ko'rish:**
```bash
curl http://localhost:8000/items
```

**Bitta elementni ko'rish:**
```bash
curl http://localhost:8000/items/1
```

### Python requests bilan test qilish:

```python
import requests

# Element qo'shish
response = requests.post(
    "http://localhost:8000/items",
    json={
        "name": "Laptop",
        "description": "Dell Laptop",
        "price": 5000000
    }
)
print(response.json())

# Barcha elementlarni olish
response = requests.get("http://localhost:8000/items")
print(response.json())
```

## GitHub'ga yuklash

### 1. Git repository yaratish

```bash
cd fastapi-test
git init
```

### 2. Fayllarni qo'shish

```bash
git add .
git commit -m "Initial commit: FastAPI test project"
```

### 3. GitHub repository yaratish

GitHub'da yangi repository yarating (masalan: `fastapi-test`)

### 4. GitHub'ga push qilish

```bash
git remote add origin https://github.com/username/fastapi-test.git
git branch -M main
git push -u origin main
```

**Eslatma:** `username` o'rniga o'zingizning GitHub username'ingizni yozing.

## Texnologiyalar

- **FastAPI** - zamonaviy, tez (yuqori samarali) web framework
- **Uvicorn** - ASGI server
- **Pydantic** - ma'lumotlarni validatsiya qilish uchun

## Xususiyatlar

- ✅ CRUD operatsiyalari (Create, Read, Update, Delete)
- ✅ Avtomatik Swagger dokumentatsiya
- ✅ Ma'lumotlarni validatsiya qilish
- ✅ Xatoliklarni boshqarish
- ✅ Oddiy va tushunarli kod

## Muallif

Test loyihasi

## Litsenziya

MIT
