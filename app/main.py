from fastapi import FastAPI

from . import store
from .models import Habit

# build variant 4
app = FastAPI(title="Habit service", version="0.1.4")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/habits")
def search(name: str = ""):
    return store.find_by_name(name)


@app.post("/habits")
def create(item: Habit):
    store.add(item.name)
    return item
