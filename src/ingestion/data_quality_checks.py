import sys
from pathlib import Path

utils_path = Path(__file__).parent.parent / 'utils'
sys.path.insert(0, str(utils_path))

from db_connection import get_connection


def check_not_null():
    """Check critical fields are not null"""
    conn = get_connection('warehouse')
    cursor = conn.cursor()
    
    checks = [
        ("fact_production", "order_id"),
        ("fact_production", "plant_key"),
        ("fact_production", "product_key"),
        ("fact_production", "quantity_produced"),
    ]
    
    print("\n=== NOT NULL Checks ===\n")
    all_passed = True
    
    for table, column in checks:
        cursor.execute(f"SELECT COUNT(*) FROM {table} WHERE {column} IS NULL")
        null_count = cursor.fetchone()[0]
        status = "✅ PASS" if null_count == 0 else "❌ FAIL"
        print(f"{status} | {table}.{column}: {null_count} nulls")
        if null_count > 0:
            all_passed = False
    
    conn.close()
    return all_passed


def check_row_counts():
    """Sanity check row counts"""
    conn = get_connection('warehouse')
    cursor = conn.cursor()
    
    print("\n=== Row Count Checks ===\n")
    
    cursor.execute("SELECT COUNT(*) FROM fact_production")
    fact_count = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM dim_plant")
    plant_count = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM dim_product")
    product_count = cursor.fetchone()[0]
    
    print(f"fact_production: {fact_count} records")
    print(f"dim_plant: {plant_count} records")
    print(f"dim_product: {product_count} records")
    
    # Expected: fact > 0, dims > 0
    all_passed = fact_count > 0 and plant_count > 0 and product_count > 0
    status = "✅ PASS" if all_passed else "❌ FAIL"
    print(f"\n{status} | All tables have data")
    
    conn.close()
    return all_passed


def check_referential_integrity():
    """Check fact table references valid dimension keys"""
    conn = get_connection('warehouse')
    cursor = conn.cursor()
    
    print("\n=== Referential Integrity Checks ===\n")
    all_passed = True
    
    # Check plant_key
    cursor.execute("""
        SELECT COUNT(*) 
        FROM fact_production f
        LEFT JOIN dim_plant p ON f.plant_key = p.plant_key
        WHERE p.plant_key IS NULL
    """)
    orphan_plants = cursor.fetchone()[0]
    status = "✅ PASS" if orphan_plants == 0 else "❌ FAIL"
    print(f"{status} | Orphan plant_key: {orphan_plants}")
    if orphan_plants > 0:
        all_passed = False
    
    # Check product_key
    cursor.execute("""
        SELECT COUNT(*) 
        FROM fact_production f
        LEFT JOIN dim_product p ON f.product_key = p.product_key
        WHERE p.product_key IS NULL
    """)
    orphan_products = cursor.fetchone()[0]
    status = "✅ PASS" if orphan_products == 0 else "❌ FAIL"
    print(f"{status} | Orphan product_key: {orphan_products}")
    if orphan_products > 0:
        all_passed = False
    
    conn.close()
    return all_passed


def run_all_checks():
    """Execute all data quality checks"""
    print("\n" + "="*50)
    print("DATA QUALITY VALIDATION")
    print("="*50)
    
    results = []
    results.append(check_not_null())
    results.append(check_row_counts())
    results.append(check_referential_integrity())
    
    print("\n" + "="*50)
    if all(results):
        print("✅ ALL CHECKS PASSED")
    else:
        print("❌ SOME CHECKS FAILED")
    print("="*50 + "\n")


if __name__ == "__main__":
    run_all_checks()