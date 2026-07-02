from sqlalchemy.orm import Session

from app.schemas import (
    BillCreate,
    BillResponse,
    BillingSummary,
    CustomerCreate,
    CustomerResponse,
)


def create_customer(db: Session, payload: CustomerCreate) -> CustomerResponse:
    """
    TODO:
    - Persist a customer.
    - Return 409 if account_number already exists.
    - Return the created customer including id and created_at.
    """
    raise NotImplementedError("Implement create_customer")


def get_customer(db: Session, customer_id: int) -> CustomerResponse:
    """
    TODO:
    - Return the customer.
    - Return 404 if the customer does not exist.
    """
    raise NotImplementedError("Implement get_customer")


def create_bill(
    db: Session,
    customer_id: int,
    payload: BillCreate,
) -> BillResponse:
    """
    TODO:
    - Return 404 if the customer does not exist.
    - Persist the bill and all usage items in one transaction.
    - Return 409 if the customer already has a bill for the same year and month.
    - Return the created bill including usage items.
    """
    raise NotImplementedError("Implement create_bill")


def list_bills(db: Session, customer_id: int) -> list[BillResponse]:
    """
    TODO:
    - Return 404 if the customer does not exist.
    - Return every bill for the customer, including usage items.
    """
    raise NotImplementedError("Implement list_bills")


def get_billing_summary(db: Session, bill_id: int) -> BillingSummary:
    """
    TODO:
    - Return 404 if the bill does not exist.
    - usage_charge = sum(units * rate_per_unit)
    - subtotal = base_charge + usage_charge
    - Apply one flat discount to the full subtotal:
        <= 100          -> 0%
        > 100 to 500    -> 5%
        > 500 to 1000   -> 10%
        > 1000          -> 15%
    - amount_due = subtotal - discount_amount
    - Round calculated monetary values and effective_discount_rate to 2 decimals.
    """
    raise NotImplementedError("Implement get_billing_summary")
