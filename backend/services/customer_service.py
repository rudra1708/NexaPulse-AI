from sqlalchemy.orm import Session
from .. import models


def get_customer_summary(db: Session):

    customers = db.query(models.Customer).all()

    total_customers = len(customers)

    cities = {}

    for customer in customers:
        city = customer.city or "Unknown"

        if city not in cities:
            cities[city] = 0

        cities[city] += 1

    return {
        "total_customers": total_customers,
        "customers_by_city": cities
    }