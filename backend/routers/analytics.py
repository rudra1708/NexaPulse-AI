from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..services.analytics_service import (get_customer_analytics,get_sales_analytics)
router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"]
)


@router.get("/customers")
def customer_analytics(
    db: Session = Depends(get_db)
):

    return get_customer_analytics(db)

@router.get("/sales")
def sales_analytics(db: Session = Depends(get_db)):
    return get_sales_analytics(db)