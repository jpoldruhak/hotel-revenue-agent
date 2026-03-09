import sqlite3
import os
from datetime import date, timedelta

DB_PATH = "/app/data/hotel_pricing.db"

def init_db():
    # Vytvoríme priečinok pre DB, ak neexistuje
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Vytvorenie tabuľky
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS internal_status (
            date TEXT PRIMARY KEY,
            occupancy_percent REAL,
            current_price REAL
        )
    ''')
    
    # Nastavenie obdobia: celý rok 2026
    start_date = date(2026, 1, 1)
    end_date = date(2026, 12, 31)
    
    current_date = start_date
    all_year_data = []
    
    print("⏳ Generujem ceny na rok 2026...")

    while current_date <= end_date:
        # current_date.weekday(): Pondelok = 0, Utorok = 1, Streda = 2 ... Nedeľa = 6
        day_of_week = current_date.weekday()
        
        # Logika cien: 
        # Pondelok, Utorok, Streda (0, 1, 2) -> 117 EUR
        # Štvrtok, Piatok, Sobota, Nedeľa (3, 4, 5, 6) -> 99 EUR
        if day_of_week in [0, 1, 2]:
            price = 117.0
        else:
            price = 99.0
            
        # Simulovaná obsadenosť (napr. základných 30%, aby mal agent s čím pracovať)
        # Môžeš tu neskôr pridať aj náhodné číslo cez random.uniform(20, 80)
        occupancy = 30.0
        
        # Formát dátumu YYYY-MM-DD je štandard pre SQL
        date_str = current_date.strftime('%Y-%m-%d')
        all_year_data.append((date_str, occupancy, price))
        
        current_date += timedelta(days=1)
    
    # Hromadné vloženie dát
    cursor.executemany('INSERT OR REPLACE INTO internal_status VALUES (?, ?, ?)', all_year_data)
    
    conn.commit()
    conn.close()
    print(f"✅ Databáza úspešne naplnená. Celkovo vložených {len(all_year_data)} dní.")

def get_hotel_data(target_date):
    """Pomocná funkcia na získanie dát pre agenta."""
    # Ošetrenie formátu: ak agent pošle 17.03.2026, zmeníme to na 2026-03-17
    if "." in target_date:
        try:
            parts = target_date.split('.')
            if len(parts) == 3:
                # Odstránime prípadné medzery a sformátujeme na YYYY-MM-DD
                target_date = f"{parts[2].strip()}-{parts[1].strip()}-{parts[0].strip()}"
        except:
            pass

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM internal_status WHERE date = ?", (target_date,))
    row = cursor.fetchone()
    conn.close()
    return row