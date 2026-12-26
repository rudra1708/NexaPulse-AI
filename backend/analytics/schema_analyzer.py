import sqlite3
from pathlib import Path


# ============================================================
# DATABASE PATH
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[1]
DB_PATH = BASE_DIR / "nexapulse.db"


# ============================================================
# GET DATABASE TABLES
# ============================================================

def get_tables():

    db = sqlite3.connect(DB_PATH)

    tables = db.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        AND name NOT LIKE 'sqlite_%'
    """).fetchall()

    db.close()

    return [table[0] for table in tables]


# ============================================================
# GET TABLE COLUMNS
# ============================================================

def get_columns(table_name):

    db = sqlite3.connect(DB_PATH)

    columns = db.execute(
        f"PRAGMA table_info({table_name})"
    ).fetchall()

    db.close()

    result = []

    for column in columns:

        result.append({
            "name": column[1],
            "type": column[2],
            "primary_key": bool(column[5])
        })

    return result


# ============================================================
# GET ROW COUNT
# ============================================================

def get_row_count(table_name):

    db = sqlite3.connect(DB_PATH)

    count = db.execute(
        f"SELECT COUNT(*) FROM {table_name}"
    ).fetchone()[0]

    db.close()

    return count


# ============================================================
# COMPLETE SCHEMA ANALYSIS
# ============================================================

def analyze_database():

    tables = get_tables()

    database_schema = {
        "database": str(DB_PATH),
        "tables": []
    }

    for table in tables:

        table_info = {
            "table_name": table,
            "row_count": get_row_count(table),
            "columns": get_columns(table)
        }

        database_schema["tables"].append(table_info)

    return database_schema


# ============================================================
# TEST
# ============================================================

if __name__ == "__main__":

    import json

    schema = analyze_database()

    print("=" * 60)
    print("NEXAPULSE AI - DATABASE SCHEMA ANALYZER")
    print("=" * 60)

    print(json.dumps(
        schema,
        indent=4
    ))