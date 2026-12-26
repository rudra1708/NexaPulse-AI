from sqlalchemy.orm import Session
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException


def get_customers(db: Session):

    try:
        result = db.execute(
            text("SELECT * FROM customers")
        )

        return [dict(row._mapping) for row in result]

    except SQLAlchemyError:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve customers from database"
        )


def get_customer(db: Session, customer_id: str):

    try:
        result = db.execute(
            text("""
                SELECT *
                FROM customers
                WHERE customerID = :customer_id
            """),
            {"customer_id": customer_id}
        ).first()

        if result is None:
            raise HTTPException(
                status_code=404,
                detail="Customer not found"
            )

        return dict(result._mapping)

    except HTTPException:
        raise

    except SQLAlchemyError:
        raise HTTPException(
            status_code=500,
            detail="Database operation failed"
        )