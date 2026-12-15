from fastapi import HTTPException
from db.dal import query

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
    
# def put_func(item_id,put_info,type_id): 
#     info_dict= put_info.model_dump(exclude_none=True)
#     keys,values = get_info_to_put(info_dict)
#     values.append(item_id)
#     result = query(f"UPDATE Puzzles SET {keys} WHERE {type_id} = %s;",(values))
#     check_if_found(result)
#     return result