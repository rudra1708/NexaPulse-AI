import sqlite3
from pathlib import Path


# Database path
BASE_DIR = Path(__file__).resolve().parent

DB_PATH = BASE_DIR / "database" / "nexapulse.db"


print("Database:")
print(DB_PATH)


# Connect
connection = sqlite3.connect(DB_PATH)

cursor = connection.cursor()


print("\nSQLite connected successfully!")


# Get tables
cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type='table'
""")

tables = cursor.fetchall()


print("\nTables:")

for table in tables:

    print("✓", table[0])


# Check rows
for table in tables:

    table_name = table[0]

    cursor.execute(
        f"SELECT COUNT(*) FROM [{table_name}]"
    )

    count = cursor.fetchone()[0]

    print(
        f"{table_name}: {count} rows"
    )


connection.close()


print("\nSQLite test completed!")
