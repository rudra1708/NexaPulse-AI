import sqlite3
from pathlib import Path


# ============================================================
# DATABASE
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[1]
DB_PATH = BASE_DIR / "nexapulse.db"


# ============================================================
# CONNECTION
# ============================================================

def get_connection():
    return sqlite3.connect(DB_PATH)


# ============================================================
# COLUMN CHECK
# ============================================================

def column_exists(table, column):

    db = get_connection()

    try:
        columns = db.execute(
            f'PRAGMA table_info("{table}")'
        ).fetchall()

        return column in [row[1] for row in columns]

    finally:
        db.close()


# ============================================================
# BAR / LINE / PIE CHART
# ============================================================

def generate_category_chart(chart):

    table = chart["table"]
    x_column = chart["x_column"]
    y_column = chart.get("y_column")
    aggregation = chart.get("aggregation")

    if not column_exists(table, x_column):
        raise ValueError(
            f"Column '{x_column}' does not exist "
            f"in table '{table}'."
        )

    if y_column and not column_exists(table, y_column):
        raise ValueError(
            f"Column '{y_column}' does not exist "
            f"in table '{table}'."
        )

    db = get_connection()

    try:

        if aggregation == "average":

            query = f"""
                SELECT
                    "{x_column}",
                    AVG("{y_column}") * 100
                FROM "{table}"
                WHERE "{x_column}" IS NOT NULL
                GROUP BY "{x_column}"
                ORDER BY AVG("{y_column}") DESC
            """

        elif aggregation == "sum":

            query = f"""
                SELECT
                    "{x_column}",
                    SUM("{y_column}")
                FROM "{table}"
                WHERE "{x_column}" IS NOT NULL
                GROUP BY "{x_column}"
                ORDER BY SUM("{y_column}") DESC
            """

        elif aggregation == "count":

            query = f"""
                SELECT
                    "{x_column}",
                    COUNT("{y_column}")
                FROM "{table}"
                WHERE "{x_column}" IS NOT NULL
                GROUP BY "{x_column}"
                ORDER BY COUNT("{y_column}") DESC
            """

        else:

            raise ValueError(
                f"Unsupported aggregation: {aggregation}"
            )

        rows = db.execute(query).fetchall()

        data = []

        for category, value in rows:

            data.append({
                "category": str(category),
                "value": round(float(value or 0), 2)
            })

        return {
            "title": chart["title"],
            "type": chart["type"].lower(),
            "x_column": x_column,
            "y_column": y_column,
            "aggregation": aggregation,
            "data": data
        }

    finally:
        db.close()


# ============================================================
# SCATTER CHART
# ============================================================

def generate_scatter_chart(chart):

    table = chart["table"]
    x_column = chart["x_column"]
    y_column = chart["y_column"]

    if not column_exists(table, x_column):
        raise ValueError(
            f"Column '{x_column}' does not exist "
            f"in table '{table}'."
        )

    if not column_exists(table, y_column):
        raise ValueError(
            f"Column '{y_column}' does not exist "
            f"in table '{table}'."
        )

    db = get_connection()

    try:

        query = f"""
            SELECT
                "{x_column}",
                "{y_column}"
            FROM "{table}"
            WHERE
                "{x_column}" IS NOT NULL
                AND "{y_column}" IS NOT NULL
        """

        rows = db.execute(query).fetchall()

        data = []

        for x_value, y_value in rows:

            data.append({
                "x": float(x_value),
                "y": float(y_value)
            })

        return {
            "title": chart["title"],
            "type": "scatter",
            "x_column": x_column,
            "y_column": y_column,
            "data": data
        }

    finally:
        db.close()


# ============================================================
# GENERATE ONE CHART
# ============================================================

def generate_chart(chart):

    chart_type = chart["type"].lower()

    # --------------------------------------------------------
    # BAR
    # --------------------------------------------------------

    if chart_type == "bar":

        return generate_category_chart(chart)

    # --------------------------------------------------------
    # PIE
    # --------------------------------------------------------

    elif chart_type == "pie":

        return generate_category_chart(chart)

    # --------------------------------------------------------
    # LINE
    # --------------------------------------------------------

    elif chart_type == "line":

        return generate_category_chart(chart)

    # --------------------------------------------------------
    # SCATTER
    # --------------------------------------------------------

    elif chart_type == "scatter":

        return generate_scatter_chart(chart)

    # --------------------------------------------------------
    # UNKNOWN
    # --------------------------------------------------------

    else:

        raise ValueError(
            f"Unsupported chart type: {chart_type}"
        )


# ============================================================
# GENERATE ALL CHARTS
# ============================================================

def generate_charts(charts):

    results = []

    for chart in charts:

        result = generate_chart(chart)

        results.append(result)

    return results