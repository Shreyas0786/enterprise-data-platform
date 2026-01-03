from db_connection import get_connection


def create_mes_schema():
    """Create MES source database schema (simulates factory system)"""
    
    conn = get_connection('mes_source')
    cursor = conn.cursor()
    
    # Plants/Facilities table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS plants (
        plant_id TEXT PRIMARY KEY,
        plant_name TEXT NOT NULL,
        location TEXT,
        capacity INTEGER
    )
    """)
    
    # Machines/Equipment table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS machines (
        machine_id TEXT PRIMARY KEY,
        machine_name TEXT NOT NULL,
        plant_id TEXT NOT NULL,
        machine_type TEXT,
        install_date DATE,
        FOREIGN KEY (plant_id) REFERENCES plants(plant_id)
    )
    """)
    
    # Production orders table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS production_orders (
        order_id TEXT PRIMARY KEY,
        plant_id TEXT NOT NULL,
        product_code TEXT NOT NULL,
        quantity_planned INTEGER,
        quantity_produced INTEGER,
        start_datetime TIMESTAMP,
        end_datetime TIMESTAMP,
        status TEXT,
        FOREIGN KEY (plant_id) REFERENCES plants(plant_id)
    )
    """)
    
    # Machine utilization events
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS machine_utilization (
        event_id INTEGER PRIMARY KEY AUTOINCREMENT,
        machine_id TEXT NOT NULL,
        order_id TEXT,
        start_datetime TIMESTAMP NOT NULL,
        end_datetime TIMESTAMP,
        status TEXT,
        FOREIGN KEY (machine_id) REFERENCES machines(machine_id),
        FOREIGN KEY (order_id) REFERENCES production_orders(order_id)
    )
    """)
    
    # Downtime events
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS downtime_events (
        downtime_id INTEGER PRIMARY KEY AUTOINCREMENT,
        machine_id TEXT NOT NULL,
        start_datetime TIMESTAMP NOT NULL,
        end_datetime TIMESTAMP,
        duration_minutes INTEGER,
        reason_code TEXT,
        reason_description TEXT,
        FOREIGN KEY (machine_id) REFERENCES machines(machine_id)
    )
    """)
    
    # Quality checks
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS quality_checks (
        check_id INTEGER PRIMARY KEY AUTOINCREMENT,
        order_id TEXT NOT NULL,
        check_datetime TIMESTAMP NOT NULL,
        check_type TEXT,
        result TEXT,
        defect_count INTEGER,
        inspector_id TEXT,
        FOREIGN KEY (order_id) REFERENCES production_orders(order_id)
    )
    """)
    
    conn.commit()
    conn.close()
    
    print("✅ MES source schema created successfully")


if __name__ == "__main__":
    create_mes_schema()