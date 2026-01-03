import sqlite3
import yaml
from pathlib import Path


def load_config():
    """Load configuration from config.yaml"""
    config_path = Path(__file__).parent.parent.parent / "config" / "config.yaml"
    with open(config_path, 'r') as f:
        return yaml.safe_load(f)


def get_connection(db_name):
    """
    Get database connection
    
    Args:
        db_name: 'mes_source' or 'warehouse'
    
    Returns:
        sqlite3.Connection
    """
    config = load_config()
    db_config = config['databases'][db_name]
    db_path = Path(__file__).parent.parent.parent / db_config['path']
    
    # Create directory if it doesn't exist
    db_path.parent.mkdir(parents=True, exist_ok=True)
    
    return sqlite3.connect(db_path)