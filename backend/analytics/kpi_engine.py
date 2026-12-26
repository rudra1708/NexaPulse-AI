import sqlite3
from pathlib import Path


# ============================================================
# DATABASE
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[1]
DB_PATH = BASE_DIR / "nexapulse.db"


# ============================================================
# DATABASE CONNECTION
# ============================================================

def get_connection():
    return sqlite3.connect(DB_PATH)


# ============================================================
# KPI CALCULATIONS
# ============================================================

def calculate_kpi(kpi):
    """
    Calculate one KPI from the actual SQLite database.
    """

    table = kpi["table"]
    column = kpi.get("column")
    calculation = kpi["calculation"].lower()

    db = get_connection()

    try:

        # ----------------------------------------------------
        # COUNT
        # ----------------------------------------------------

        if calculation == "count":

            query = f"""
                SELECT COUNT("{column}")
                FROM "{table}"
            """

            value = db.execute(query).fetchone()[0]


        # ----------------------------------------------------
        # AVERAGE
        # ----------------------------------------------------

        elif calculation == "average":

            query = f"""
                SELECT AVG("{column}")
                FROM "{table}"
                WHERE "{column}" IS NOT NULL
            """

            value = db.execute(query).fetchone()[0]

            if value is not None:
                value = round(value, 2)


        # ----------------------------------------------------
        # SUM
        # ----------------------------------------------------

        elif calculation == "sum":

            query = f"""
                SELECT SUM("{column}")
                FROM "{table}"
            """

            value = db.execute(query).fetchone()[0]

            if value is not None:
                value = round(value, 2)


        # ----------------------------------------------------
        # PERCENTAGE / RATE
        # ----------------------------------------------------

        elif calculation in ["percentage", "rate"]:

            # Special handling for ChurnFlag
            if column == "ChurnFlag":

                total_query = f"""
                    SELECT COUNT(*)
                    FROM "{table}"
                """

                churn_query = f"""
                    SELECT COUNT(*)
                    FROM "{table}"
                    WHERE "{column}" = 1
                """

                total = db.execute(
                    total_query
                ).fetchone()[0]

                churned = db.execute(
                    churn_query
                ).fetchone()[0]

                if total == 0:
                    value = 0
                else:
                    value = round(
                        (churned / total) * 100,
                        2
                    )

            else:

                query = f"""
                    SELECT
                        AVG(CASE
                            WHEN "{column}" = 1
                            THEN 1.0
                            ELSE 0.0
                        END) * 100
                    FROM "{table}"
                """

                value = db.execute(
                    query
                ).fetchone()[0]

                if value is not None:
                    value = round(value, 2)


        # ----------------------------------------------------
        # UNKNOWN CALCULATION
        # ----------------------------------------------------

        else:

            raise ValueError(
                f"Unsupported KPI calculation: {calculation}"
            )

        return value or 0

    finally:

        db.close()


# ============================================================
# CALCULATE ALL KPIs
# ============================================================

def calculate_kpis(kpis):

    results = []

    for kpi in kpis:

        value = calculate_kpi(kpi)

        results.append({
            "name": kpi["name"],
            "value": value,
            "calculation": kpi["calculation"],
            "table": kpi["table"],
            "column": kpi.get("column"),
            "description": kpi.get(
                "description",
                ""
            )
        })

    return results