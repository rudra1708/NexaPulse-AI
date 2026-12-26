from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from ..services.report_service import get_report_summary


router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


@router.get("/summary")
def report_summary(
    db: Session = Depends(get_db)
):
    return get_report_summary(db)