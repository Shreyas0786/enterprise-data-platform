import random
from datetime import datetime, timedelta
from db_connection import get_connection, load_config


def generate_sample_data():
    """Generate realistic MES sample data"""
    
    config = load_config()
    gen_config = config['data_generation']
    
    conn = get_connection('mes_source')
    cursor = conn.cursor()
    
    # 1. Insert Plants
    plants = [
        ('P001', 'Cleveland Plant', 'Cleveland, OH', 5000),
        ('P002', 'Detroit Plant', 'Detroit, MI', 4500),
        ('P003', 'Chicago Plant', 'Chicago, IL', 6000)
    ]
    cursor.executemany(
        "INSERT OR IGNORE INTO plants VALUES (?, ?, ?, ?)", 
        plants
    )
    
    # 2. Insert Machines (5 per plant)
    machines = []
    for plant_id, plant_name, _, _ in plants:
        for i in range(1, 6):
            machine_id = f"{plant_id}-M{i:02d}"
            machine_name = f"CNC Machine {i}"
            machine_type = random.choice(['Lathe', 'Mill', 'Grinder', 'Press'])
            install_date = '2020-01-01'
            machines.append((machine_id, machine_name, plant_id, machine_type, install_date))
    
    cursor.executemany(
        "INSERT OR IGNORE INTO machines VALUES (?, ?, ?, ?, ?)", 
        machines
    )
    
    print(f"✅ Inserted {len(plants)} plants and {len(machines)} machines")
    
    # 3. Generate Production Orders (100 orders over 2024)
    start_date = datetime.strptime(gen_config['start_date'], '%Y-%m-%d')
    end_date = datetime.strptime(gen_config['end_date'], '%Y-%m-%d')
    
    orders = []
    for i in range(1, 101):
        order_id = f"ORD-2024-{i:04d}"
        plant_id = random.choice([p[0] for p in plants])
        product_code = f"PROD-{random.randint(100, 999)}"
        quantity_planned = random.randint(100, 1000)
        quantity_produced = int(quantity_planned * random.uniform(0.85, 1.0))
        
        order_start = start_date + timedelta(days=random.randint(0, 350))
        order_end = order_start + timedelta(hours=random.randint(4, 48))
        status = random.choice(['Completed', 'Completed', 'Completed', 'In Progress'])
        
        orders.append((
            order_id, plant_id, product_code, quantity_planned, quantity_produced,
            order_start.strftime('%Y-%m-%d %H:%M:%S'),
            order_end.strftime('%Y-%m-%d %H:%M:%S'),
            status
        ))
    
    cursor.executemany(
        "INSERT OR IGNORE INTO production_orders VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        orders
    )
    
    print(f"✅ Inserted {len(orders)} production orders")
    
    conn.commit()
    conn.close()
    print("✅ Sample MES data generation complete")


if __name__ == "__main__":
    generate_sample_data()