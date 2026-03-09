import sqlite3
import os

DB_PATH = "/app/data/hotel_pricing.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Tabuľka pre našu aktuálnu obsadenosť a ceny
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS internal_status (
            date TEXT PRIMARY KEY,
            occupancy_percent REAL,
            current_price REAL
        )
    ''')
    
    # Vložíme testovacie dáta na najbližšie dni
    test_data = [
        ('2026-03-15', 45.0, 120.0),
        ('2026-03-16', 50.0, 120.0),
        ('2026-03-17', 85.0, 150.0), # Tu už máme skoro plno!
    ]
    
    cursor.executemany('INSERT OR REPLACE INTO internal_status VALUES (?, ?, ?)', test_data)
    conn.commit()
    conn.close()
    print(f"✅ Databáza inicializovaná v {DB_PATH}")

def get_hotel_data(target_date):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM internal_status WHERE date = ?", (target_date,))
    row = cursor.fetchone()
    conn.close()
    return row