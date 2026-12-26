from sqlalchemy import Column, Integer, String, Float, Date
from .database import Base


class Customer(Base):

    __tablename__ = "customers"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    customer_name = Column(
        String,
        nullable=False
    )

    email = Column(
        String
    )

    phone = Column(
        String
    )

    city = Column(
        String
    )

    age = Column(
        Integer
    )

    gender = Column(
        String
    )

    total_spend = Column(
        Float,
        default=0
    )