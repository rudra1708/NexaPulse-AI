from sqlalchemy.orm import Session
from sqlalchemy import text


def get_customer_analytics(db: Session):

    result = db.execute(
        text("""
            SELECT
                COUNT(*) AS total_customers,
                COALESCE(AVG(tenure), 0) AS average_tenure,
                COALESCE(AVG(MonthlyCharges), 0) AS average_monthly_charges,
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
    ).mappings().first()

    total_customers = int(result["total_customers"] or 0)

    average_tenure = float(
        result["average_tenure"] or 0
    )

    average_monthly_charges = float(
        result["average_monthly_charges"] or 0
    )

    churned_customers = int(
        result["churned_customers"] or 0
    )

    if total_customers > 0:
        churn_rate = (
            churned_customers / total_customers
        ) * 100
    else:
        churn_rate = 0

    return {
        "total_customers": total_customers,
        "average_tenure": round(average_tenure, 2),
        "average_monthly_charges": round(
            average_monthly_charges, 2
        ),
        "churned_customers": churned_customers,
        "churn_rate": round(churn_rate, 2)
    }


def get_sales_analytics(db: Session):

    result = db.execute(
        text("""
            SELECT
                "Order Date" AS order_date,
                SUM("Sales") AS revenue
            FROM sales
            GROUP BY "Order Date"
            ORDER BY "Order Date"
        """)
    )

    return [
        {
            "date": row.order_date,
            "revenue": float(row.revenue or 0)
        }
        for row in result
    ]