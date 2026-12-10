"""
Annotated + Depends

fastapi dev ch5/06_annotated.py
"""

from typing import Annotated
from fastapi import FastAPI, Depends

app = FastAPI()

# dependency function
def get_pagination(skip: int = 0, limit: int = 100):
    return {"skip": skip, "limit": limit}

# before using endpoint, the dependency function will be called and the return value will be passed to the endpoint function
@app.get("/items/")
async def read_items(pagination: Annotated[dict, Depends(get_pagination)]):
    return pagination