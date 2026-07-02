from datetime import datetime
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field

CURRENT_YEAR = datetime.now().year

NonEmptyText = Annotated[str, Field(min_length=1)]
MoneyNonNegative = Annotated[float, Field(ge=0)]
PositiveNumber = Annotated[float, Field(gt=0)]


class CustomerCreate(BaseModel):
    full_name: NonEmptyText
    account_number: Annotated[str, Field(pattern=r"^ACC-\d{6}$")]
    email: EmailStr


class CustomerResponse(CustomerCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime


class UsageItemCreate(BaseModel):
    category: NonEmptyText
    description: str | None = None
    units: PositiveNumber
    rate_per_unit: PositiveNumber


class UsageItemResponse(UsageItemCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int


class BillCreate(BaseModel):
    billing_year: Annotated[int, Field(ge=2020, le=CURRENT_YEAR)]
    billing_month: Annotated[int, Field(ge=1, le=12)]
    meter_type: Literal["Residential", "Commercial", "Industrial"]
    base_charge: MoneyNonNegative
    usage_items: Annotated[list[UsageItemCreate], Field(min_length=1)]


class BillResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    customer_id: int
    billing_year: int
    billing_month: int
    meter_type: str
    base_charge: float
    created_at: datetime
    usage_items: list[UsageItemResponse]


class BillingSummary(BaseModel):
    bill_id: int
    billing_year: int
    billing_month: int
    base_charge: float
    usage_charge: float
    subtotal: float
    discount_amount: float
    amount_due: float
    effective_discount_rate: float
    discount_band: str
