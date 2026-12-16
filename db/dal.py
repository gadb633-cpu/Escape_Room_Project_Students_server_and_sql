import mysql.connector

def connection_db():
    con = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password="kodkod",
        database="escape_room_db",
        use_pure=True)
    return con

def query(query,params=()):
    con=connection_db()
    try:
        cursor = con.cursor(dictionary=True)
        cursor.execute(query,params)
        con.commit()
        return cursor.lastrowid or cursor.rowcount
    except Exception as e:
        con.rollback()
        return e
    finally:
        cursor.close()
        con.close()
        
def fue_query(game_query,queries):
    con=connection_db()
    try:
        cursor = con.cursor(dictionary=True)
        cursor.execute(game_query[0],game_query[1])
        last_row_id = cursor.lastrowid
        for q in queries:
            cursor.execute(q[0] ,(q[1],last_row_id))
        con.commit()
        return cursor.rowcount
    except Exception as e:
        con.rollback()
        print(e)
    finally:
        cursor.close()
        con.close()
               
def select_query(query,params=(),fetchall = True):
    con=connection_db()
    try:
        cursor = con.cursor(dictionary=True)
        cursor.execute(query,params)
        if fetchall:
            result = cursor.fetchall()
        else:
            result = cursor.fetchone() 
        return result
    except Exception as e:
        return e
    finally:
        cursor.close()
        con.close()