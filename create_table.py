from db.dal import query,select_query

def create_tables():
    query('''
        CREATE TABLE IF NOT EXISTS Rooms(  
        room_id int NOT NULL PRIMARY KEY AUTO_INCREMENT,
        name VARCHAR(50) NOT NULL,
        difficulty VARCHAR(50) NOT NULL,
        duration_minutes INT,
        max_players INT CHECK (max_players >=2),
        is_active BOOLEAN DEFAULT True);''')
    query('''
        CREATE TABLE IF NOT EXISTS Teams(  
        team_id int NOT NULL PRIMARY KEY AUTO_INCREMENT,
        name VARCHAR(50) NOT NULL,
        players_count INT);''')
    query('''
        CREATE TABLE IF NOT EXISTS Puzzles(  
        puzzle_id int NOT NULL PRIMARY KEY AUTO_INCREMENT,
        room_id int,
        question VARCHAR(255) NOT NULL,
        answer VARCHAR(255) NOT NULL,
        puzzle_type VARCHAR(50) NOT NULL,
        hint VARCHAR(255));''')
    query('''
        CREATE TABLE IF NOT EXISTS Bookings(  
        booking_id int NOT NULL PRIMARY KEY AUTO_INCREMENT,
        room_id INT NOT NULL,
        team_id INT NOT NULL,
        start_time DATETIME,
        status VARCHAR(20));''')
    query('''
        CREATE TABLE IF NOT EXISTS Games(  
        game_id int NOT NULL PRIMARY KEY AUTO_INCREMENT,
        booking_id INT NOT NULL,
        status VARCHAR(20),
        time_used INT,
        hints_used INT,
        mistakes INT,
        solved_count INT,
        score INT);''')
    query('''
        CREATE TABLE IF NOT EXISTS Game_puzzles(  
        game_puzzles_id int NOT NULL PRIMARY KEY AUTO_INCREMENT,
        game_id INT ,
        puzzle_id INT ,
        is_solved BOOLEAN,
        hint_used INT);''')