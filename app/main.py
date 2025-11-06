from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, conint

app = FastAPI(title="Testing Demo")

class Item(BaseModel):
    name: str
    quantity: conint(ge=0) = 0

# In-memory store
DB: dict[int, Item] = {}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/items/{item_id}", status_code=201)
def create_item(item_id: int, item: Item):
    if item_id in DB:
        raise HTTPException(status_code=409, detail="Item already exists")
    DB[item_id] = item
    return {"id": item_id, **item.model_dump()}

@app.get("/items/{item_id}")
def read_item(item_id: int):
    item = DB.get(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Not found")
    return {"id": item_id, **item.model_dump()}

@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    if item_id not in DB:
        raise HTTPException(status_code=404, detail="Not found")
    DB[item_id] = item
    return {"id": item_id, **item.model_dump()}

@app.delete("/items/{item_id}", status_code=204)
def delete_item(item_id: int):
    if item_id not in DB:
        raise HTTPException(status_code=404, detail="Not found")
    del DB[item_id]
    return
