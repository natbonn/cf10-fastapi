"""
Nested Models

fastapi dev ch3/04_nested_models.py
"""
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# {
#     "name": "Laptop",
#     "price": 5.00,
#     "images": [
#         {"url": "http://example1.com", "name": "Laptop 1"},
#         {"url": "http://example2.com", "name": "Laptop 2"}
#     ]
# }

class Image(BaseModel):
    url: str
    name: str

class Item(BaseModel):
    name: str
    price: float
    images: list[Image] = []

@app.post("/items/")
async def create_item(item: Item):
    return item