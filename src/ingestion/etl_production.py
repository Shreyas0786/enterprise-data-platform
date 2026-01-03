import sys
from pathlib import Path
from datetime import datetime

utils_path = Path(__file__).parent.parent / 'utils'
sys.path.insert(0, str(utils_path))

from db_connection import get_connection


def extract_from_mes():
    """Extract production data from MES source"""
    conn = get_connection('mes_source')
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT 
            po.order_id,
            po.plant_id,
            po.product_code,
            po.quantity_planned,
            po.quantity_produced,
            po.start_datetime,
            po.end_datetime,
            po.status,
            p.plant_name,
            p.location,
            p.capacity
        FROM production_orders po
        JOIN plants p ON po.plant_id = p.plant_id
    """)
    
    data = cursor.fetchall()
    conn.close()
    
    print(f"✅ Extracted {len(data)} production orders from MES")
    return data


def load_dimensions(data):
    """Load dimension tables"""
    conn = get_connection('warehouse')
    cursor = conn.cursor()
    
    # Load dim_plant
    plants = set((row[1], row[8], row[9], row[10]) for row in data)
    for plant_id, plant_name, location, capacity in plants:
        cursor.execute("""
            INSERT OR IGNORE INTO dim_plant (plant_id, plant_name, location, capacity, effective_date)
            VALUES (?, ?, ?, ?, ?)
        """, (plant_id, plant_name, location, capacity, datetime.now().date()))
    
    # Load dim_product
    products = set(row[2] for row in data)
    for product_code in products:
        cursor.execute("""
            INSERT OR IGNORE INTO dim_product (product_code, effective_date)
            VALUES (?, ?)
        """, (product_code, datetime.now().date()))
    
    conn.commit()
    conn.close()
    print(f"✅ Loaded {len(plants)} plants and {len(products)} products to dimensions")


def load_facts(data):
    """Load fact_production table"""
    conn = get_connection('warehouse')
    cursor = conn.cursor()
    
    for row in data:
        order_id, plant_id, product_code = row[0], row[1], row[2]
        qty_planned, qty_produced = row[3], row[4]
        start_dt, end_dt, status = row[5], row[6], row[7]
        
        # Get surrogate keys
        cursor.execute("SELECT plant_key FROM dim_plant WHERE plant_id = ?", (plant_id,))
        plant_key = cursor.fetchone()[0]
        
        cursor.execute("SELECT product_key FROM dim_product WHERE product_code = ?", (product_code,))
        product_key = cursor.fetchone()[0]
        
        # Date key (YYYYMMDD format)
        date_key = int(start_dt[:10].replace('-', ''))
        
        # Calculate duration
        start = datetime.strptime(start_dt, '%Y-%m-%d %H:%M:%S')
        end = datetime.strptime(end_dt, '%Y-%m-%d %H:%M:%S')
        duration_hours = (end - start).total_seconds() / 3600
        
        cursor.execute("""
            INSERT INTO fact_production 
            (order_id, date_key, plant_key, product_key, quantity_planned, 
             quantity_produced, start_datetime, end_datetime, duration_hours, status)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (order_id, date_key, plant_key, product_key, qty_planned, 
              qty_produced, start_dt, end_dt, duration_hours, status))
    
    conn.commit()
    conn.close()
    print(f"✅ Loaded {len(data)} records to fact_production")


def run_etl():
    """Execute full ETL pipeline"""
    print("\n=== Starting ETL Pipeline ===\n")
    
    data = extract_from_mes()
    load_dimensions(data)
    load_facts(data)
    
    print("\n=== ETL Complete ===\n")


if __name__ == "__main__":
    run_etl()