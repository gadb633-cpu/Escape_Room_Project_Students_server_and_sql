from fastapi import HTTPException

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