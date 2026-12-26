from sqlalchemy.orm import Session
from sqlalchemy import text


def get_customer_kpis(db: Session):

    print("KPI: function started")

    query = text("""
        SELECT
            COUNT(*) AS total_customers,

            COALESCE(AVG(tenure), 0) AS average_tenure,

            COALESCE(
                SUM(
                    CASE
                        WHEN SeniorCitizen = 1 THEN 1
                        ELSE 0
                    END
                ),
                0
            ) AS senior_citizens,

            COALESCE(
                SUM(
                    CASE
                        WHEN Churn = 'Yes' THEN 1
                        ELSE 0
                    END
                ),
                0
            ) AS churned_customers

        FROM customers
    """)

    print("KPI: executing query")

    result = db.execute(query).mappings().first()

    print("KPI: query completed")

    total_customers = int(
        result["total_customers"] or 0
    )

    average_tenure = float(
        result["average_tenure"] or 0
    )

    senior_citizens = int(
        result["senior_citizens"] or 0
    )

    churned_customers = int(
        result["churned_customers"] or 0
    )

    if total_customers > 0:

        senior_citizen_percentage = (
            senior_citizens / total_customers
        ) * 100

        churn_rate = (
            churned_customers / total_customers
        ) * 100

    else:

        senior_citizen_percentage = 0
        churn_rate = 0

    print("KPI: calculations completed")

    return {
        "total_customers": total_customers,
        "average_tenure": round(average_tenure, 2),
        "senior_citizens": senior_citizens,
        "senior_citizen_percentage": round(
            senior_citizen_percentage, 2
        ),
        "churned_customers": churned_customers,
        "churn_rate": round(churn_rate, 2)
    }