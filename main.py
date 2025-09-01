# https://youtu.be/iWS9ogMPOI0?si=jnP6qYntiMtSStyK 参考動画

from fastapi import FastAPI, HTTPException

app = FastAPI()

items = []

@app.get("/")
def root():
    return {"Hello":"World"}

@app.post("/items")
def create_items(item: str):
    items.append(item)
    return items
#curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:8000/items?item=apple' appleを追加するコマンド

@app.get("/items")
def list_items(limit: int = 10): #幾つリストから返すかを指定(デフォルトで10に設定)
    return items[0:limit]
#curl -X GET 'http://127.0.0.1:8000/items?limit=3' 3つ取得するコマンド

@app.get("/items/{item_id}")
def create_item(item_id: int) -> str:
    if item_id < len(items):
        item = items[item_id]
        return item
    else:
        raise HTTPException(status_code=404, detail="Item not found")
#curl -X GET http://127.0.0.1:8000/items/0 0番目を取得するコマンド
