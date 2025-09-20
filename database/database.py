import sqlite3

conn = sqlite3.connect("parking.db")
mycursur = conn.cursor()
mycursur.execute("CREATE TABLE IF NOT EXISTS parking (name TEXT, model TEXT, plate TEXT, color TEXT)")