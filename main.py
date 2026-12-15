from fastapi import FastAPI
from create_table import create_tables
from db.dal import select_query,query
from pydantic import BaseModel,Field,PositiveInt
from typing import Literal
from helper_func import get_info_to_put,check_if_found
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

class Team(BaseModel):
    name:str
    players_count:PositiveInt
        
@app.get("/rooms")
def get_all_rooms():
    result = select_query("SELECT * FROM Rooms;")
    check_if_found(result)
    return result

@app.post("/rooms")
def add_room(room:Room):
    result = query("INSERT INTO Rooms(name,difficulty,duration_minutes,max_players,is_active) VALUES(%s,%s,%s,%s,%s);",
                   (room.name,room.difficulty,room.duration_minutes,room.max_players,room.is_active))
    return result

@app.get("/rooms/{room_id}")
def get_room_by_id(room_id:int):
    result= select_query("SELECT * FROM Rooms WHERE room_id = %s;",(room_id,))
    check_if_found(result)
    return result

@app.put("/rooms/{room_id}")
def put_room(room_id:int,room:Put_room):
    room_dict= room.model_dump(exclude_none=True)
    keys,values = get_info_to_put(room_dict)
    values.append(room_id)
    result = query(f"UPDATE Rooms SET {keys} WHERE room_id = %s;",(values))
    check_if_found(result)
    return result

@app.delete("/rooms/{room_id}") # TODO to add val booking
def delete_room(room_id:int):
    result = query("DELETE FROM Rooms WHERE room_id = %s;",(room_id,))
    check_if_found(result)
    return result    

@app.patch("/rooms/{room_id}/active")
def is_active(room_id:int,value:bool):
    result = query("UPDATE Rooms SET is_active = %s WHERE room_id = %s;",(value,room_id))
    check_if_found(result)
    return result

@app.get("/teams")
def get_all_teams():
    result = select_query("SELECT * FROM Teams;")
    check_if_found(result)
    return result

@app.post("/teams")
def add_team(team:Team):
    result = query("INSERT INTO Teams(name,players_count) VALUES(%s,%s);",
                   (team.name,team.players_count))
    return result

@app.get("/teams/{team_id}")
def get_team_by_id(team_id:int):
    result= select_query("SELECT * FROM Teams WHERE team_id = %s;",(team_id,))
    check_if_found(result)
    return result

@app.put("/teams/{team_id}")
def put_team(team_id:int,team:Team):
    team_dict= team.model_dump(exclude_none=True)
    keys,values = get_info_to_put(team_dict)
    values.append(team_id)
    result = query(f"UPDATE Teams SET {keys} WHERE team_id = %s;",(values))
    check_if_found(result)
    return result
    
@app.delete("/teams/{team_id}")  
def delete_team(team_id:int):
    result = query("DELETE FROM Teams WHERE team_id = %s;",(team_id,))
    check_if_found(result)
    return result