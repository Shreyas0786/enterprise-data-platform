import sys
from pathlib import Path
from datetime import datetime, timedelta

utils_path = Path(__file__).parent.parent / 'utils'
sys.path.insert(0, str(utils_path))

from db_connection import get_connection


def populate_date_dimension():
    """Populate date dimension for 2024"""
    conn = get_connection('warehouse')
    cursor = conn.cursor()
    
    start_date = datetime(2024, 1, 1)
    end_date = datetime(2024, 12, 31)
    
    current_date = start_date
    records = []
    
    while current_date <= end_date:
        date_key = int(current_date.strftime('%Y%m%d'))
        year = current_date.year
        quarter = (current_date.month - 1) // 3 + 1
        month = current_date.month
        month_name = current_date.strftime('%B')
        day = current_date.day
        day_of_week = current_date.weekday()
        day_name = current_date.strftime('%A')
        is_weekend = 1 if day_of_week >= 5 else 0
        
        records.append((
            date_key, current_date.strftime('%Y-%m-%d'), year, quarter, 
            month, month_name, day, day_of_week, day_name, is_weekend
        ))
        
        current_date += timedelta(days=1)
    
    cursor.executemany("""
        INSERT OR IGNORE INTO dim_date 
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, records)
    
    conn.commit()
    conn.close()
    
    print(f"✅ Populated {len(records)} dates in dim_date")


if __name__ == "__main__":
    populate_date_dimension()