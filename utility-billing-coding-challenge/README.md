# Utility Billing API — 30-Minute Coding Challenge

## Purpose

Complete the service-layer implementation for a production-style Python API.

This backup challenge retains the same functional pattern and difficulty as the Tax Filing API exercise:

- Three related entities: Customer, Bill, and Usage Item
- Five REST endpoints
- Relational database persistence
- Two uniqueness rules
- Input validation
- `400`, `404`, and `409` error handling
- Parent-child transaction handling
- Summary calculation
- Automated tests

The starter project removes setup and boilerplate work so the complete exercise can reasonably be attempted in 30 minutes.

## Time Limit

**30 minutes**

## What Is Already Provided

- FastAPI application and route definitions
- SQLAlchemy database configuration
- File-based SQLite persistence
- ORM models and relationships
- Database uniqueness constraints
- Pydantic validation schemas
- Validation-error conversion from `422` to `400`
- In-memory SQLite setup for automated tests
- Public automated tests
- Sample API requests

## Candidate Task

Complete all five functions in:

```text
app/services.py
```

You may add private helper functions in the same file.

Do not change endpoint paths, request structures, response structures, or business rules.

---

# Requirements

## Customer

| Field | Type | Rules |
|---|---|---|
| `full_name` | string | Required and non-empty |
| `account_number` | string | Required, format `ACC-XXXXXX`, unique |
| `email` | string | Required and valid email |

## Bill

| Field | Type | Rules |
|---|---|---|
| `billing_year` | integer | Between 2020 and the current year |
| `billing_month` | integer | Between 1 and 12 |
| `meter_type` | string | `Residential`, `Commercial`, or `Industrial` |
| `base_charge` | number | Greater than or equal to 0 |
| `usage_items` | list | At least one item |

## Usage Item

| Field | Type | Rules |
|---|---|---|
| `category` | string | Required and non-empty |
| `description` | string | Optional |
| `units` | number | Greater than 0 |
| `rate_per_unit` | number | Greater than 0 |

## Duplicate Rules

Reject with `409 Conflict` when:

1. A customer already exists with the same `account_number`.
2. A customer already has a bill for the same `billing_year` and `billing_month`.

---

# Endpoints

## `POST /customers`

Create a customer.

Expected result:

```http
201 Created
```

Return the created customer with generated `id` and `created_at`.

## `GET /customers/{id}`

Return the customer.

Return `404` when the customer does not exist.

## `POST /customers/{id}/bills`

Create a bill with usage items.

Return:

- `201` when created
- `404` when the customer does not exist
- `409` when a bill already exists for the customer, year, and month

The bill and its usage items must be persisted as one transaction.

## `GET /customers/{id}/bills`

Return all bills belonging to the customer, including usage items.

Return `404` when the customer does not exist.

## `GET /bills/{id}/summary`

Return the calculated billing summary.

Return `404` when the bill does not exist.

---

# Billing Calculation

For each usage item:

```text
item_charge = units × rate_per_unit
```

```text
usage_charge = sum(item_charge)
subtotal = base_charge + usage_charge
```

Apply one flat discount to the full subtotal:

| Subtotal | Discount |
|---|---:|
| Up to `100` | 0% |
| Above `100` and up to `500` | 5% |
| Above `500` and up to `1,000` | 10% |
| Above `1,000` | 15% |

```text
discount_amount = subtotal × discount_rate
amount_due = subtotal - discount_amount
effective_discount_rate = (discount_amount / subtotal) × 100
```

Round calculated monetary values and `effective_discount_rate` to two decimal places.

Example summary:

```json
{
  "bill_id": 1,
  "billing_year": 2026,
  "billing_month": 6,
  "base_charge": 25.0,
  "usage_charge": 105.0,
  "subtotal": 130.0,
  "discount_amount": 6.5,
  "amount_due": 123.5,
  "effective_discount_rate": 5.0,
  "discount_band": "5%"
}
```

---

# Error Responses

All errors must contain a `detail` field.

| Code | When |
|---|---|
| `400` | Invalid input |
| `404` | Customer or bill not found |
| `409` | Duplicate account number or duplicate billing period |

---

# Database Behavior

The running API uses a file-based SQLite database:

```text
sqlite:///./utility_billing.db
```

Data remains available after the API restarts.

Automated tests use isolated in-memory SQLite:

```text
sqlite://
```

No separate database installation is required.

---

# Installation

## Required Environment

- Python 3.11 or later
- Git
- A terminal
- VS Code, PyCharm, or another Python editor

## macOS or Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Windows PowerShell

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run the Tests

```bash
pytest -q
```

The health test passes immediately. The remaining tests fail until `app/services.py` is completed.

## Run the API

```bash
uvicorn app.main:app --reload
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

---

# Suggested 30-Minute Flow

| Time | Activity |
|---|---|
| 0–3 minutes | Read requirements and inspect models/tests |
| 3–8 minutes | Implement customer creation and retrieval |
| 8–18 minutes | Implement bill creation, relationships, and duplicates |
| 18–23 minutes | Implement bill listing |
| 23–28 minutes | Implement billing summary |
| 28–30 minutes | Run tests and fix obvious issues |

---

# Evaluation

| Area | Weight |
|---|---:|
| All endpoints and persistence | 25% |
| Validation and HTTP errors | 20% |
| Relationships and transaction handling | 20% |
| Duplicate prevention | 15% |
| Billing calculation accuracy | 15% |
| Code clarity | 5% |

## Mandatory Failure Conditions

The solution should not pass when any of these are missing:

- Database persistence
- Customer-to-bill and bill-to-usage-item relationships
- Duplicate account-number protection
- Duplicate customer/year/month bill protection
- Billing summary calculation
- Required `404` and `409` handling

---

# Interview Follow-Up

After coding, be prepared to explain:

1. Why database constraints are still needed when the API checks duplicates.
2. How the bill and usage-item insert should be kept atomic.
3. What happens when two duplicate requests arrive concurrently.
4. Which discount boundaries require tests.
5. How the design would change for one million bills per minute.
