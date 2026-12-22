from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

app = FastAPI()

class Item(BaseModel):
    name: str
    price: float = Field(gt=0)

items = []

@app.get("/items")
def get_items():
    return items

@app.post("/items", status_code=201)
def add_item(item: Item):
    items.append(item)
    return item

@app.get("/items/{item_id}")
def get_item(item_id: int):
    if 0 <= item_id < len(items):
        return items[item_id]
    return JSONResponse(status_code=404, content={"detail": "Topilmadi"})
