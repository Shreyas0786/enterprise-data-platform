import sys
from pathlib import Path

utils_path = Path(__file__).parent.parent / 'utils'
sys.path.insert(0, str(utils_path))

from db_connection import get_connection


def production_summary_by_plant():
    """Key metrics by plant"""
    conn = get_connection('warehouse')
    cursor = conn.cursor()
    
    query = """
        SELECT 
            p.plant_name,
            COUNT(f.production_key) as total_orders,
            SUM(f.quantity_planned) as total_planned,
            SUM(f.quantity_produced) as total_produced,
            ROUND(AVG(f.quantity_produced * 100.0 / f.quantity_planned), 2) as avg_yield_pct,
            ROUND(AVG(f.duration_hours), 2) as avg_duration_hours
        FROM fact_production f
        JOIN dim_plant p ON f.plant_key = p.plant_key
        GROUP BY p.plant_name
        ORDER BY total_produced DESC
    """
    
    cursor.execute(query)
    results = cursor.fetchall()
    
    print("\n=== Production Summary by Plant ===\n")
    print(f"{'Plant':<20} {'Orders':<10} {'Planned':<12} {'Produced':<12} {'Yield %':<10} {'Avg Hours':<12}")
    print("-" * 86)
    
    for row in results:
        print(f"{row[0]:<20} {row[1]:<10} {row[2]:<12} {row[3]:<12} {row[4]:<10} {row[5]:<12}")
    
    conn.close()


def top_products():
    """Top 10 products by volume"""
    conn = get_connection('warehouse')
    cursor = conn.cursor()
    
    query = """
        SELECT 
            pr.product_code,
            COUNT(f.production_key) as order_count,
            SUM(f.quantity_produced) as total_produced
        FROM fact_production f
        JOIN dim_product pr ON f.product_key = pr.product_key
        GROUP BY pr.product_code
        ORDER BY total_produced DESC
        LIMIT 10
    """
    
    cursor.execute(query)
    results = cursor.fetchall()
    
    print("\n=== Top 10 Products by Volume ===\n")
    print(f"{'Product Code':<15} {'Orders':<10} {'Total Produced':<15}")
    print("-" * 40)
    
    for row in results:
        print(f"{row[0]:<15} {row[1]:<10} {row[2]:<15}")
    
    conn.close()


if __name__ == "__main__":
    production_summary_by_plant()
    top_products()