from db.dal import query,select_query


def create_tables():
    query('''
        CREATE TABLE IF NOT EXISTS Rooms(  
        room_id int NOT NULL PRIMARY KEY AUTO_INCREMENT,
        name VARCHAR(50) NOT NULL,
        difficulty VARCHAR(50) NOT NULL,
        duration_minutes INT,
        max_players INT,
        is_active BOOLEAN);''')
    query('''
        CREATE TABLE IF NOT EXISTS Teams(  
        team_id int NOT NULL PRIMARY KEY AUTO_INCREMENT,
        name VARCHAR(50) NOT NULL,
        players_count INT
        );''')
    query('''
        CREATE TABLE IF NOT EXISTS Puzzles(  
        puzzle_id int NOT NULL PRIMARY KEY AUTO_INCREMENT,
        room_id int,
        CONSTRAINT fk_Person
        FOREIGN KEY (room_id)
        REFERENCES Rooms(room_id),
        question VARCHAR(255) NOT NULL,
        answer VARCHAR(255) NOT NULL,
        puzzle_type VARCHAR(50) NOT NULL,
        hint VARCHAR(255)
        );''')
    query('''
        CREATE TABLE IF NOT EXISTS Bookings(  
        booking_id int NOT NULL PRIMARY KEY AUTO_INCREMENT,
        room_id int,
        CONSTRAINT fk_Room
        FOREIGN KEY (room_id)
        REFERENCES Rooms(room_id),
        team_id INT,
        CONSTRAINT fk_team
        FOREIGN KEY (team_id)
        REFERENCES Teams(team_id),
        start_time TIMESTAMP,
        status VARCHAR(20)
        );''')
    query('''
        CREATE TABLE IF NOT EXISTS Games(  
        game_id int NOT NULL PRIMARY KEY AUTO_INCREMENT,
        booking_id int,
        CONSTRAINT fk_booking
        FOREIGN KEY (booking_id)
        REFERENCES Bookings(booking_id),
        status VARCHAR(20),
        time_used TIMESTAMP,
        hints_used INT,
        mistakes INT,
        solved_count INT,
        score INT
        );''')
    query('''
        CREATE TABLE IF NOT EXISTS Game_puzzles(  
        game_puzzles_id int NOT NULL PRIMARY KEY AUTO_INCREMENT,
        game_id int UNIQUE,
        CONSTRAINT fk_game
        FOREIGN KEY (game_id)
        REFERENCES Games(game_id),
        puzzle_id INT UNIQUE,
        CONSTRAINT fk_puzzle
        FOREIGN KEY (puzzle_id)
        REFERENCES Puzzles(puzzle_id),
        is_solved BOOLEAN,
        hint_used INT
        );''')