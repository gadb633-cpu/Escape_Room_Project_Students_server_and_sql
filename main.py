from fastapi import FastAPI
from helper_func import create_tables

app = FastAPI()
create_tables()


@app.get("/")
def get_all():
    return "hello"