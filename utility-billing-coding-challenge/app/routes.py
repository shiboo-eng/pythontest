from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app import services
from app.database import get_db
from app.schemas import (
    BillCreate,
    BillResponse,
    BillingSummary,
    CustomerCreate,
    CustomerResponse,
)

router = APIRouter()


@router.post(
    "/customers",
    response_model=CustomerResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_customer(
    payload: CustomerCreate,
    db: Session = Depends(get_db),
) -> CustomerResponse:
    return services.create_customer(db, payload)


@router.get("/customers/{customer_id}", response_model=CustomerResponse)
def get_customer(
    customer_id: int,
    db: Session = Depends(get_db),
) -> CustomerResponse:
    return services.get_customer(db, customer_id)


@router.post(
    "/customers/{customer_id}/bills",
    response_model=BillResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_bill(
    customer_id: int,
    payload: BillCreate,
    db: Session = Depends(get_db),
) -> BillResponse:
    return services.create_bill(db, customer_id, payload)


@router.get(
    "/customers/{customer_id}/bills",
    response_model=list[BillResponse],
)
def list_bills(
    customer_id: int,
    db: Session = Depends(get_db),
) -> list[BillResponse]:
    return services.list_bills(db, customer_id)


@router.get("/bills/{bill_id}/summary", response_model=BillingSummary)
def get_billing_summary(
    bill_id: int,
    db: Session = Depends(get_db),
) -> BillingSummary:
    return services.get_billing_summary(db, bill_id)
