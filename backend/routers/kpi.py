from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session

from ..database import get_db

from ..services.kpi_service import get_customer_kpis


router = APIRouter(
    prefix="/kpi",
    tags=["KPI"]
)


@router.get("/customers")
def customer_kpis(
    db: Session = Depends(get_db)
):

    return get_customer_kpis(db)