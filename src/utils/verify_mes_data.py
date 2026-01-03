from db_connection import get_connection


def verify_data():
    """Quick verification of MES data"""
    
    conn = get_connection('mes_source')
    cursor = conn.cursor()
    
    # Count records in each table
    tables = ['plants', 'machines', 'production_orders']
    
    print("\n=== MES Source Database Summary ===\n")
    for table in tables:
        cursor.execute(f"SELECT COUNT(*) FROM {table}")
        count = cursor.fetchone()[0]
        print(f"{table.upper()}: {count} records")
    
    # Sample production orders
    print("\n=== Sample Production Orders ===\n")
    cursor.execute("""
        SELECT order_id, plant_id, product_code, quantity_planned, status
        FROM production_orders
        LIMIT 5
    """)
    
    for row in cursor.fetchall():
        print(f"Order: {row[0]} | Plant: {row[1]} | Product: {row[2]} | Qty: {row[3]} | Status: {row[4]}")
    
    conn.close()


if __name__ == "__main__":
    verify_data()