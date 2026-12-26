from pydantic import BaseModel, Field
from typing import Optional


class CustomerResponse(BaseModel):
    customerID: str = Field(..., min_length=1, max_length=20)

    gender: Optional[str] = None
    SeniorCitizen: Optional[int] = Field(default=None, ge=0, le=1)

    Partner: Optional[str] = None
    Dependents: Optional[str] = None

    tenure: Optional[int] = Field(default=None, ge=0)

    PhoneService: Optional[str] = None
    MultipleLines: Optional[str] = None
    InternetService: Optional[str] = None

    OnlineSecurity: Optional[str] = None
    OnlineBackup: Optional[str] = None
    DeviceProtection: Optional[str] = None
    TechSupport: Optional[str] = None

    StreamingTV: Optional[str] = None
    StreamingMovies: Optional[str] = None

    Contract: Optional[str] = None
    PaperlessBilling: Optional[str] = None
    PaymentMethod: Optional[str] = None

    MonthlyCharges: Optional[float] = Field(default=None, ge=0)
    TotalCharges: Optional[float] = Field(default=None, ge=0)

    Churn: Optional[str] = None

    class Config:
        from_attributes = True