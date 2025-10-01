from pydantic import BaseModel
from typing import List

class Store(BaseModel):
    id : int
    name : str
    location : str
    items : List[str]

class ItemList(BaseModel):
    items: List[str]

