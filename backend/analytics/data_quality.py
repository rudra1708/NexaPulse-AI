import sqlite3
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[1]

DB_PATH = BASE_DIR / "nexapulse.db"


def check_database():

    db = sqlite3.connect(DB_PATH)

    cursor = db.cursor()

    print("=" * 60)
    print("NEXAPULSE AI - DATA QUALITY CHECK")
    print("=" * 60)

    tables = cursor.execute(
        """
        SELECT name
        FROM sqlite_master
        WHERE type='table'
        """
    ).fetchall()

    print("\nTABLES:")

    for table in tables:

        table_name = table[0]

        count = cursor.execute(
            f"SELECT COUNT(*) FROM {table_name}"
        ).fetchone()[0]

        print(
            f"{table_name:<15} : {count:,} rows"
        )


    print("\nCUSTOMERS DATA:")

    customer_count = cursor.execute(
        "SELECT COUNT(*) FROM customers"
    ).fetchone()[0]

    churned = cursor.execute(
        """
        SELECT COUNT(*)
        FROM customers
        WHERE Churn = 'Yes'
        """
    ).fetchone()[0]

    active = cursor.execute(
        """
        SELECT COUNT(*)
        FROM customers
        WHERE Churn = 'No'
        """
    ).fetchone()[0]

    print(
        f"Total Customers : {customer_count:,}"
    )

    print(
        f"Churned         : {churned:,}"
    )

    print(
        f"Active          : {active:,}"
    )


    print("\nNULL CHECK:")

    columns = cursor.execute(
        "PRAGMA table_info(customers)"
    ).fetchall()

    for column in columns:

        column_name = column[1]

        null_count = cursor.execute(
            f"""
            SELECT COUNT(*)
            FROM customers
            WHERE "{column_name}" IS NULL
            """
        ).fetchone()[0]

        if null_count > 0:

            print(
                f"{column_name:<25} : "
                f"{null_count:,} NULL values"
            )


    print("\nNUMERIC CHECK:")

    avg_tenure = cursor.execute(
        """
        SELECT AVG(tenure)
        FROM customers
        """
    ).fetchone()[0]

    avg_monthly = cursor.execute(
        """
        SELECT AVG(MonthlyCharges)
        FROM customers
        """
    ).fetchone()[0]

    print(
        f"Average Tenure       : {avg_tenure:.2f}"
    )

    print(
        f"Average Monthly Bill : {avg_monthly:.2f}"
    )


    print("\nCHURN RATE:")

    if customer_count > 0:

        churn_rate = (
            churned /
            customer_count
        ) * 100

    else:

        churn_rate = 0


    print(
        f"Churn Rate : {churn_rate:.2f}%"
    )


    print("=" * 60)

    db.close()


if __name__ == "__main__":

    check_database()