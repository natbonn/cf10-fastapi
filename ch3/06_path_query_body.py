"""
Path, Query, and Body Parameters


"""

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name: str
    price: float

@app.put("/items/{item_id}")    # update
async def update_item(
        item_id: int,           # path_parameter
        item: Item,             # body
        q: str | None = None    # query_parameter
):
    result = {"item_id": item_id, **item.model_dump()}
    if q:
        result["q"] = q
    return result