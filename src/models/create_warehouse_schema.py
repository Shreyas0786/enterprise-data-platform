import sys
from pathlib import Path

# Add utils to path
utils_path = Path(__file__).parent.parent / 'utils'
sys.path.insert(0, str(utils_path))

from db_connection import get_connection


def create_warehouse_schema():
    """Create dimensional model in warehouse (Kimball approach)"""
    
    conn = get_connection('warehouse')
    cursor = conn.cursor()
    
    # Dimension: Plants
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS dim_plant (
        plant_key INTEGER PRIMARY KEY AUTOINCREMENT,
        plant_id TEXT UNIQUE NOT NULL,
        plant_name TEXT,
        location TEXT,
        capacity INTEGER,
        effective_date DATE,
        is_current BOOLEAN DEFAULT 1
    )
    """)
    
    # Dimension: Products
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS dim_product (
        product_key INTEGER PRIMARY KEY AUTOINCREMENT,
        product_code TEXT UNIQUE NOT NULL,
        product_category TEXT,
        effective_date DATE,
        is_current BOOLEAN DEFAULT 1
    )
    """)
    
    # Dimension: Date
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS dim_date (
        date_key INTEGER PRIMARY KEY,
        date DATE UNIQUE NOT NULL,
        year INTEGER,
        quarter INTEGER,
        month INTEGER,
        month_name TEXT,
        day INTEGER,
        day_of_week INTEGER,
        day_name TEXT,
        is_weekend BOOLEAN
    )
    """)
    
    # Fact: Production
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS fact_production (
        production_key INTEGER PRIMARY KEY AUTOINCREMENT,
        order_id TEXT NOT NULL,
        date_key INTEGER NOT NULL,
        plant_key INTEGER NOT NULL,
        product_key INTEGER NOT NULL,
        quantity_planned INTEGER,
        quantity_produced INTEGER,
        start_datetime TIMESTAMP,
        end_datetime TIMESTAMP,
        duration_hours REAL,
        status TEXT,
        load_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (date_key) REFERENCES dim_date(date_key),
        FOREIGN KEY (plant_key) REFERENCES dim_plant(plant_key),
        FOREIGN KEY (product_key) REFERENCES dim_product(product_key)
    )
    """)
    
    conn.commit()
    conn.close()
    
    print("✅ Data warehouse schema created successfully")


if __name__ == "__main__":
    create_warehouse_schema()