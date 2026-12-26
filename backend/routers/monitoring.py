from fastapi import APIRouter, HTTPException

from ..services.model_monitoring_service import (
    run_monitoring
)


router = APIRouter(
    prefix="/monitoring",
    tags=["ML Monitoring"]
)


@router.get("/health")
def monitoring_health():

    return {
        "status": "healthy",
        "service": "Evidently ML Monitoring"
    }


@router.post("/run")
def run_ml_monitoring():

    try:

        result = run_monitoring()

        return result

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )