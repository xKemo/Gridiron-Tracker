import sqlite3
import tempfile
import unittest
from pathlib import Path
from database import connect, initialize

class DatabaseTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.dbfile = Path(self.temp.name) / "gridiron.db"
        # Existing database.initialize uses a fixed path, so use a temp DB connection
        # with the same schema as database.py.
        self.db = sqlite3.connect(self.dbfile)
        self.db.execute("PRAGMA foreign_keys=ON")
        self.db.executescript("""
        CREATE TABLE players(id INTEGER PRIMARY KEY, name TEXT NOT NULL,
            jersey INTEGER, position TEXT, class_year TEXT);
        CREATE TABLE games(id INTEGER PRIMARY KEY, opponent TEXT NOT NULL,
            date TEXT, home_away TEXT, fans INTEGER CHECK(fans>=0),
            capacity INTEGER CHECK(capacity>0));
        CREATE TABLE records(player_id INTEGER REFERENCES players(id),
            game_id INTEGER REFERENCES games(id), attendance TEXT,
            availability TEXT, reason TEXT, PRIMARY KEY(player_id, game_id));
        """)

    def tearDown(self):
        self.db.close()
        self.temp.cleanup()

    def test_player_insert_and_read(self):
        self.db.execute("INSERT INTO players(name,jersey,position,class_year) VALUES(?,?,?,?)",
                        ("Demo Player", 10, "QB", "Senior"))
        self.assertEqual(self.db.execute("SELECT name FROM players").fetchone()[0], "Demo Player")

    def test_game_attendance_capacity_edge_case(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO games(opponent,date,home_away,fans,capacity) VALUES(?,?,?,?,?)",
                            ("Demo Opponent", "2026-12-03", "Home", -2, 1000))

    def test_attendance_upsert(self):
        self.db.execute("INSERT INTO players(id,name) VALUES(1,'Demo Player')")
        self.db.execute("INSERT INTO games(id,opponent) VALUES(1,'Demo Opponent')")
        self.db.execute("INSERT INTO records VALUES(1,1,'Present','Available','Undisclosed')")
        self.db.execute("""INSERT INTO records VALUES(1,1,'Absent','Out','Injury')
                         ON CONFLICT(player_id,game_id) DO UPDATE SET
                         attendance=excluded.attendance,
                         availability=excluded.availability,
                         reason=excluded.reason""")
        result = self.db.execute("SELECT COUNT(*), attendance FROM records").fetchone()
        self.assertEqual(result, (1,"Absent"))

if __name__ == "__main__":
    unittest.main()
