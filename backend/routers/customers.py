from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from .. import crud


router = APIRouter(
    prefix="/customers",
    tags=["Customers"]
)


@router.get("/")
def get_customers(
    db: Session = Depends(get_db)
):
    return crud.get_customers(db)


@router.get("/{customer_id}")
def get_customer(
    customer_id: str,
    db: Session = Depends(get_db)
):
    customer = crud.get_customer(
        db,
        customer_id
    )

    if customer is None:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return customer