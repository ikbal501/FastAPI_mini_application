from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return "Welcome home page"


@app.get("/by")
def by():
    return "by guys"


@app.get("/buy")
def fc():
    return "Buy littile things"


@app.get("/sum")
def sum(a: int, b: int):
    return a * b
