
def get_info_to_put(room:dict):
    keys= []
    value=[]
    for k,v in room.items():
        keys.append(str(k)+"="+"%s")
        value.append(v)
    keys = ", ".join(keys)
    return keys,value