# https://youtu.be/iWS9ogMPOI0?si=jnP6qYntiMtSStyK 参考動画

#ローカルサーバー -> uvicorn main:app reload
#APIドキュメント -> http://127.0.0.1:8000/docs/

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    text: str = None # Noneを入れることで入力が必須ではなくなる
    is_done: bool = False

items = []

@app.get("/")
def root():
    return {"Hello":"World"}

@app.post("/items")
def create_items(item: Item):
    items.append(item)
    return items
#curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:8000/items?item=apple' appleを追加するコマンド
#curl -X POST -H "Content-Type: application/json" -d '{"text":"apple"}' 'http://127.0.0.1:8000/items?item' -> pydanticで追加するコマンド

@app.get("/items", response_model=list[Item])
def list_items(limit: int = 10): #幾つリストから返すかを指定(デフォルトで10に設定)
    return items[0:limit]
#curl -X GET 'http://127.0.0.1:8000/items?limit=3' 3つ取得するコマンド

@app.get("/items/{item_id}", response_model=Item)
def create_item(item_id: int) -> Item:
    if item_id < len(items):
        item = items[item_id]
        return item
    else:
        raise HTTPException(status_code=404, detail="Item not found")
#curl -X GET http://127.0.0.1:8000/items/0 0番目を取得するコマンド
