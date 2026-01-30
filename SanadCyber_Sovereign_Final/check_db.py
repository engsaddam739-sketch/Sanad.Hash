import sqlite3
import os

db_path = r'C:\Users\Eng Saddam Sami\.gemini\antigravity\scratch\sanad-cyber\instance\sanad.db'

if os.path.exists(db_path):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("SELECT id, evidence_path FROM incident_report")
    rows = cursor.fetchall()
    print("Database Records:")
    for row in rows:
        print(f"ID: {row[0]}, Path: {row[1]}")
    conn.close()
else:
    print(f"Database not found at {db_path}")
