import sqlite3
from pathlib import Path

def connect():
    db = sqlite3.connect(Path(__file__).with_name('gridiron.db'))
    db.execute('PRAGMA foreign_keys=ON')
    return db

def initialize():
    with connect() as db:
        db.executescript('''CREATE TABLE IF NOT EXISTS players(id INTEGER PRIMARY KEY, name TEXT NOT NULL, jersey INTEGER, position TEXT, class_year TEXT);
CREATE TABLE IF NOT EXISTS games(id INTEGER PRIMARY KEY, opponent TEXT NOT NULL, date TEXT, home_away TEXT, fans INTEGER CHECK(fans>=0), capacity INTEGER CHECK(capacity>0));
CREATE TABLE IF NOT EXISTS records(player_id INTEGER REFERENCES players(id), game_id INTEGER REFERENCES games(id), attendance TEXT, availability TEXT, reason TEXT, PRIMARY KEY(player_id,game_id));''')
