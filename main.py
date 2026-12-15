from importlib.metadata import files
from fastapi import FastAPI,HTTPException
from create_table import create_tables
from db.dal import select_query,query
from pydantic import BaseModel,Field,PositiveInt
from typing import Literal
from helper_func import get_info_to_put
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app:FastAPI):
    create_tables()
    yield

app = FastAPI(lifespan=lifespan)

class Room(BaseModel):
    name:str = Field(min_length=1)
    difficulty:Literal["EASY","MEDIUM","HARD"]
    duration_minutes:PositiveInt
    max_players:int =Field(ge=2)
    is_active:bool = Field(default=True)
    
class Put_room(BaseModel):
    name:str = Field(default=None,min_length=1)
    difficulty:Literal["EASY","MEDIUM","HARD"]=Field(default=None)
    duration_minutes:PositiveInt = Field(default=None)
    max_players:int =Field(ge=2,default=None)
    
@app.get("/rooms")
def get_all_rooms():
    result = select_query("SELECT * FROM Rooms;")
    if not result:
        raise HTTPException(status_code=404,detail="not found!!")
    return result

@app.post("/rooms")
def add_room(room:Room):
    result = query("INSERT INTO Rooms(name,difficulty,duration_minutes,max_players,is_active) VALUES(%s,%s,%s,%s,%s);",
                   (room.name,room.difficulty,room.duration_minutes,room.max_players,room.is_active))
    return result

@app.get("/rooms/{room_id}")
def get_room_by_id(room_id:int):
    result= select_query("SELECT * FROM Rooms WHERE id = %s;",(room_id,))
    if not result:
        raise HTTPException(status_code=404,detail="not found!!")
    return result

@app.put("/rooms/{room_id}")
def put_room(room_id:int,room:Put_room):
    room_dict= room.model_dump(exclude_none=True)
    keys,values = get_info_to_put(room_dict)
    values.append(room_id)
    result = query(f"UPDATE Rooms SET {keys} WHERE room_id = %s;",(values))
    if not result:
        raise HTTPException(status_code=404,detail="not found!!")
    return result

@app.delete("/rooms/{room_id}") # TODO to add val booking
def delete_room(room_id:int):
    result = query("DELETE FROM Rooms WHERE room_id = %s;",(room_id,))
    if not result:
        raise HTTPException(status_code=404,detail="not found!!")
    return result    

