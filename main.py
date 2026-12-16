from unittest import result
from fastapi import FastAPI,HTTPException
from create_table import create_tables
from db.dal import select_query,query,fue_query
from pydantic import BaseModel,Field,PositiveInt
from typing import Literal
from helper_func import get_info_to_put,check_if_found,check_answer,check_room_id,check_time_coincides,check_time_in_the_past,check_team_id
from contextlib import asynccontextmanager
from datetime import datetime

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

class Puzzle(BaseModel):
    question:str = None
    answer:str = None
    puzzle_type:Literal["TEXT","NUMBER"] = None
    hint:str=None

class Booking(BaseModel):
    room_id:int
    team_id:int
    start_time:datetime
    status:Literal["ACTIVE","COMPLETED","CANCELLED"] ="ACTIVE"

class Game(BaseModel):
    status:Literal["IN_PROGRESS","FINISHED"]
    hints_used:int = 0
    mistakes:int = 0
    solved_count:int = 0
    score:int = 0

# class Game_puzzle(BaseModel):
#     game_id:int
#     puzzle_id:int
            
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
    result= select_query("SELECT * FROM Rooms WHERE room_id = %s;",(room_id,),fetchall=False)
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

@app.delete("/rooms/{room_id}")
def delete_room(room_id:int):
    result_booking = select_query("SELECT COUNT(*) as room_count_booking FROM Bookings WHERE room_id = %s;",(room_id,))["room_count_booking"]
    if not result_booking:
        raise HTTPException(status_code=409,detail="you cant to delete!!")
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
    result= select_query("SELECT * FROM Teams WHERE team_id = %s;",(team_id,),fetchall=False)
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
    result_booking = select_query("SELECT COUNT(*) as team_count_booking FROM Bookings WHERE team_id = %s;",(team_id,))["team_count_booking"]
    if not result_booking:
        raise HTTPException(status_code=409,detail="you cant to delete!!")
    result = query("DELETE FROM Teams WHERE team_id = %s;",(team_id,))
    check_if_found(result)
    return result

@app.get("/rooms/{room_id}/puzzles")
def get_all_puzzles(room_id:int):
    result = select_query("SELECT * FROM Puzzles WHERE room_id = %s;",(room_id,))
    check_if_found(result)
    return result

@app.post("/rooms/{room_id}/puzzles")
def add_puzzle(room_id:int,puzzle:Puzzle):
    result = query("INSERT INTO Puzzles(room_id,question,answer,puzzle_type,hint) VALUES(%s,%s,%s,%s,%s);",
            (room_id,puzzle.question,puzzle.answer,puzzle.puzzle_type,puzzle.hint))
    return result

@app.put("/puzzles/{puzzle_id}")
def update_puzzle(puzzle_id:int,puzzle:Puzzle):
    puzzle_dict= puzzle.model_dump(exclude_none=True)
    keys,values = get_info_to_put(puzzle_dict)
    values.append(puzzle_id)
    result = query(f"UPDATE Puzzles SET {keys} WHERE puzzle_id = %s;",(values))
    check_if_found(result)
    return result

@app.delete("/puzzles/{puzzle_id}")
def delete_puzzle(puzzle_id:int):
    result = query("DELETE FROM Puzzles WHERE puzzle_id = %s;",(puzzle_id,))
    check_if_found(result)
    return result

@app.post("/bookings")
def add_booking(booking:Booking):
    players = select_query("SELECT * FROM Teams WHERE team_id = %s;",(booking.team_id,),fetchall=False)["players_count"]
    check_room_id(booking.room_id,players)
    check_team_id(booking.team_id)
    check_time_in_the_past(booking.start_time)
    check_time_coincides(booking.start_time,booking.room_id)
    result = query("INSERT INTO Bookings(room_id,team_id,start_time,status) VALUES(%s,%s,%s,%s);",
                   (booking.room_id,booking.team_id,booking.start_time,booking.status))
    return result

@app.get("/bookings")
def get_all_bookings():
    result = select_query("SELECT * FROM Bookings;")
    check_if_found(result)
    return result

@app.get("/bookings/{booking_id}")
def get_booking_by_id(booking_id:int):
    result= select_query("SELECT * FROM Bookings WHERE booking_id= %s;",(booking_id,),fetchall=False)
    check_if_found(result)
    return result

@app.patch("/bookings/{booking_id}/cancel")
def cancelled_booking(booking_id:int):
    time_booking = select_query("SELECT * FROM Bookings WHERE booking_id=%s;",(booking_id,),fetchall=False)
    check_time_in_the_past(time_booking["start_time"])
    result = query("UPDATE Bookings SET status = %s WHERE booking_id = %s;",("CANCELLED",booking_id))
    check_if_found(result)
    return result

@app.post("/bookings/{booking_id}/start")
def start_game(booking_id:int,game:Game):
    queries = []
    exists_booking = get_booking_by_id(booking_id)
    if_already_start_game = select_query("SELECT * FROM Games WHERE booking_id = %s;",(booking_id,))
    if if_already_start_game:
        raise HTTPException(status_code=409,detail="game already started!")
    room_id = get_room_by_id(exists_booking["room_id"])
    puzzles_by_room = select_query("SELECT * FROM Puzzles WHERE room_id = %s;",(room_id["room_id"],))
    game_query = ("INSERT INTO Games(booking_id,status,time_used,hints_used,mistakes,solved_count,score) VALUES(%s,%s,%s,%s,%s,%s,%s);",
                   (booking_id,game.status,room_id["duration_minutes"],game.hints_used,game.mistakes,game.solved_count,game.score))
    for p in puzzles_by_room:
        queries.append(("INSERT INTO Game_puzzles(puzzle_id,game_id) VALUES(%s,%s);",p["puzzle_id"]))
    result = fue_query(game_query,queries)
    return result