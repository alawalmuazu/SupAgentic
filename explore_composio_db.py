#!/usr/bin/env python3
import sqlite3
from pathlib import Path

# Path to composio.db
db_path = Path("hot_repos/omi/plugins/composio/data/composio.db")

if db_path.exists():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Get all tables
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = [row[0] for row in cursor.fetchall()]

    print("=== Composio Database Tables ===")
    for table in tables:
        print(f"\n--- {table} ---")
        # Get columns
        cursor.execute(f"PRAGMA table_info({table})")
        columns = [row[1] for row in cursor.fetchall()]
        print("Columns:", columns)
        # Get first few rows
        try:
            cursor.execute(f"SELECT * FROM {table} LIMIT 5")
            rows = cursor.fetchall()
            print("Sample rows:")
            for row in rows:
                print(row)
        except Exception as e:
            print(f"Error fetching rows: {e}")

    conn.close()
else:
    print(f"Database not found at {db_path}")
