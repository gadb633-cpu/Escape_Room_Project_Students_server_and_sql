from fastapi import HTTPException
from db.dal import query,select_query
from datetime import datetime

def get_info_to_put(room:dict):
    keys= []
    value=[]
    for k,v in room.items():
        keys.append(str(k)+"="+"%s")
        value.append(v)
    keys = ", ".join(keys)
    return keys,value

def check_if_found(result):
    if not result:
        raise HTTPException(status_code=404,detail="not found!!")

def check_answer(puzzle,correct_answer):
    if puzzle["puzzle_type"] =="TEXT":
        if correct_answer.strip().upper() == puzzle["answer"]:
            return True
        return False
    elif puzzle["puzzle_type"] =="NUMBER":
        if str(correct_answer) == puzzle["answer"]:
            return True
        return False
    
def check_room_id(room_id,players):
    result = select_query("SELECT * FROM Rooms WHERE room_id = %s;",(room_id,),fetchall=False)
    if not result:
        raise HTTPException(status_code=404,detail="room id not found!!")
    if not result["is_active"]:
        raise HTTPException(status_code=409,detail="room not active!!")
    if result["max_players"] < players:
        raise HTTPException(status_code=409,detail="it's to much players!!")
            
def check_team_id(team_id):  
    result = select_query("SELECT COUNT(*) as count_team_id FROM Teams WHERE team_id = %s;",(team_id,),fetchall=False)["count_team_id"]
    if not result:
        raise HTTPException(status_code=409,detail="team id not found!!")

def check_time_in_the_past(new_time):
    if datetime.now().date() > new_time.date():
        if datetime.now().time() > new_time.time():
            raise HTTPException(status_code=409,detail="Time in the past!")
    
def check_time_coincides(new_time,room_id):
    duration_minutes = select_query("SELECT duration_minutes FROM Rooms WHERE room_id = %s;",(room_id,),fetchall=False)
    booking_room = select_query("SELECT * FROM Bookings WHERE room_id = %s AND status != 'CANCELLED';",(room_id,))
    for booking in booking_room:
        if new_time.date() != booking["start_time"].date():
            continue
        elif new_time.hour < booking["start_time"].hour + (duration_minutes["duration_minutes"]*60) and new_time.hour > booking["start_time"].hour - (duration_minutes["duration_minutes"]*60):
            raise HTTPException(status_code=409,detail="the time coincides!!")