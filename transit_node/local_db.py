import sqlite3
from datetime import datetime

class LocalDatabase:
    def __init__(self, db_name="aquashield_local.db"):
        # Initialize database connection (creates the file if it does not exist)
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        # sync_status: 0 = offline/unsynced, 1 = successfully synced to cloud
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS sensor_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT,
                temperature REAL,
                ph REAL,
                dissolved_oxygen REAL,
                is_anomaly BOOLEAN,
                sync_status INTEGER DEFAULT 0 
            )
        ''')
        self.conn.commit()

    def insert_log(self, data):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.cursor.execute('''
            INSERT INTO sensor_logs (timestamp, temperature, ph, dissolved_oxygen, is_anomaly)
            VALUES (?, ?, ?, ?, ?)
        ''', (timestamp, data['temperature'], data['ph'], data['dissolved_oxygen'], data['is_anomaly']))
        self.conn.commit()
        print(f"   └── [SQLite] Data buffered locally at {timestamp}")

    def close_connection(self):
        self.conn.close()