from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

class Item(BaseModel):
    name:str
    price:float


Items = []

@app.get("/items")
def get_items():
    return Items


@app.post("/items", status_code=201)
def add_item(item: Item):
    item.append(item)
    return item


@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id < 0 or item_id >= len(Items):
        return HTTPException(status_code=404, detail="Mahsulot topilmadi")

    return Items[item_id]