from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    name: str
    price: float


items = []


# TODO: Define a GET /health route.


# TODO: Define a POST /items route.


# TODO: Define a GET /items route.


# TODO: Define a GET /items/{item_id} route.
