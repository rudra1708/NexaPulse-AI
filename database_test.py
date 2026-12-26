import sqlite3
from pathlib import Path


# ============================================================
# DATABASE PATH
# ============================================================

BASE_DIR = Path(__file__).resolve().parent

DB_PATH = BASE_DIR / "database" / "nexapulse.db"


# ============================================================
# CHECK DATABASE EXISTS
# ============================================================

print("=" * 60)
print("NexaPulse AI - Database Test")
print("=" * 60)

print("\nDatabase location:")
print(DB_PATH)


if not DB_PATH.exists():

    print("\n❌ Database not found!")
    print("Run database_setup.py first.")

    exit()


print("\n✓ Database file found")


# ============================================================
# CONNECT DATABASE
# ============================================================

connection = sqlite3.connect(DB_PATH)

cursor = connection.cursor()


print("\n✓ Database connected successfully")


# ============================================================
# GET TABLES
# ============================================================

cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type='table'
    ORDER BY name
""")

tables = cursor.fetchall()


print("\n" + "=" * 60)
print("TABLES")
print("=" * 60)


if not tables:

    print("❌ No tables found")

else:

    for table in tables:

        print("✓", table[0])


# ============================================================
# CHECK EACH TABLE
# ============================================================

print("\n" + "=" * 60)
print("TABLE ROW COUNTS")
print("=" * 60)


for table in tables:

    table_name = table[0]

    cursor.execute(
        f"SELECT COUNT(*) FROM [{table_name}]"
    )

    count = cursor.fetchone()[0]

    print(
        f"✓ {table_name}: {count} rows"
    )


# ============================================================
# SHOW COLUMNS
# ============================================================

print("\n" + "=" * 60)
print("TABLE STRUCTURE")
print("=" * 60)


for table in tables:

    table_name = table[0]

    print(f"\n[{table_name}]")

    cursor.execute(
        f"PRAGMA table_info([{table_name}])"
    )

    columns = cursor.fetchall()

    for column in columns:

        column_name = column[1]
        column_type = column[2]

        print(
            f"  • {column_name} ({column_type})"
        )


# ============================================================
# SHOW SAMPLE DATA
# ============================================================

print("\n" + "=" * 60)
print("SAMPLE DATA")
print("=" * 60)


for table in tables:

    table_name = table[0]

    print(f"\n--- {table_name} ---")

    cursor.execute(
        f"SELECT * FROM [{table_name}] LIMIT 3"
    )

    rows = cursor.fetchall()

    for row in rows:

        print(row)


# ============================================================
# CLOSE DATABASE
# ============================================================

connection.close()


print("\n" + "=" * 60)
print("DATABASE TEST COMPLETED")
print("=" * 60)