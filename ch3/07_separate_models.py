"""
Separate Models
Create / Update / Response models


"""

from pydantic import BaseModel, Field

class Item(BaseModel):          # create model - ορίζουμε τα πεδία που θέλουμε να δεχτούμε από τον χρήστη
    name: str = Field(min_length=1, max_length=10)
    price: float = Field(gt=0)

class ItemUpdate(BaseModel):    # update model - ορίζουμε τα πεδία που θέλουμε να δεχτούμε από τον χρήστη για update
        name: str | None = Field(default=None, min_length=1, max_length=10)
        price: float | None = Field(default=None, gt=0)

class ItemResponse(BaseModel):  # response model - ορίζουμε μόνο τα πεδία που θέλουμε να επιστρέψουμε στον χρήστη
    id: int
    name: str
    price: float

