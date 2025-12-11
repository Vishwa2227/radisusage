from fastapi import FastAPI
import redis

app = FastAPI()


r = redis.Redis(host="localhost", port=6379, db=0)

@app.get("/set/{key}/{value}")
def set_value(key: str, value: str):
    r.set(key, value)
    return {"status": "saved"}

@app.get("/get/{key}")
def get_value(key: str):
    value = r.get(key)
    if value:
        return value.decode()
    return "Key not found"
