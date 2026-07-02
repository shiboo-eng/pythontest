from fastapi.testclient import TestClient


VALID_CUSTOMER = {
    "full_name": "Carlos Rivera",
    "account_number": "ACC-123456",
    "email": "carlos@example.com",
}

VALID_BILL = {
    "billing_year": 2026,
    "billing_month": 6,
    "meter_type": "Residential",
    "base_charge": 25,
    "usage_items": [
        {
            "category": "Electricity",
            "description": "Monthly electricity usage",
            "units": 300,
            "rate_per_unit": 0.25,
        },
        {
            "category": "Water",
            "description": "Monthly water usage",
            "units": 20,
            "rate_per_unit": 1.5,
        },
    ],
}


def create_customer(client: TestClient, payload: dict | None = None) -> dict:
    response = client.post("/customers", json=payload or VALID_CUSTOMER)
    assert response.status_code == 201
    return response.json()


def create_bill(
    client: TestClient,
    customer_id: int,
    payload: dict | None = None,
) -> dict:
    response = client.post(
        f"/customers/{customer_id}/bills",
        json=payload or VALID_BILL,
    )
    assert response.status_code == 201
    return response.json()


def test_health(client: TestClient) -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_and_get_customer(client: TestClient) -> None:
    created = create_customer(client)

    response = client.get(f"/customers/{created['id']}")

    assert response.status_code == 200
    assert response.json()["account_number"] == "ACC-123456"
    assert "created_at" in response.json()


def test_duplicate_account_number_returns_409(client: TestClient) -> None:
    create_customer(client)

    response = client.post("/customers", json=VALID_CUSTOMER)

    assert response.status_code == 409
    assert "detail" in response.json()


def test_invalid_customer_returns_400(client: TestClient) -> None:
    response = client.post(
        "/customers",
        json={
            "full_name": "",
            "account_number": "123456",
            "email": "not-an-email",
        },
    )

    assert response.status_code == 400
    assert "detail" in response.json()


def test_missing_customer_returns_404(client: TestClient) -> None:
    response = client.get("/customers/999")

    assert response.status_code == 404
    assert "detail" in response.json()


def test_create_bill_with_usage_items(client: TestClient) -> None:
    customer = create_customer(client)

    created = create_bill(client, customer["id"])

    assert created["customer_id"] == customer["id"]
    assert created["billing_year"] == 2026
    assert created["billing_month"] == 6
    assert len(created["usage_items"]) == 2


def test_bill_for_missing_customer_returns_404(client: TestClient) -> None:
    response = client.post("/customers/999/bills", json=VALID_BILL)

    assert response.status_code == 404
    assert "detail" in response.json()


def test_duplicate_bill_for_same_period_returns_409(client: TestClient) -> None:
    customer = create_customer(client)
    create_bill(client, customer["id"])

    response = client.post(
        f"/customers/{customer['id']}/bills",
        json=VALID_BILL,
    )

    assert response.status_code == 409
    assert "detail" in response.json()


def test_list_bills_includes_usage_items(client: TestClient) -> None:
    customer = create_customer(client)
    create_bill(client, customer["id"])

    response = client.get(f"/customers/{customer['id']}/bills")

    assert response.status_code == 200
    body = response.json()
    assert len(body) == 1
    assert len(body[0]["usage_items"]) == 2


def test_summary_calculation(client: TestClient) -> None:
    customer = create_customer(client)
    bill = create_bill(client, customer["id"])

    response = client.get(f"/bills/{bill['id']}/summary")

    assert response.status_code == 200
    assert response.json() == {
        "bill_id": bill["id"],
        "billing_year": 2026,
        "billing_month": 6,
        "base_charge": 25.0,
        "usage_charge": 105.0,
        "subtotal": 130.0,
        "discount_amount": 6.5,
        "amount_due": 123.5,
        "effective_discount_rate": 5.0,
        "discount_band": "5%",
    }


def test_missing_bill_summary_returns_404(client: TestClient) -> None:
    response = client.get("/bills/999/summary")

    assert response.status_code == 404
    assert "detail" in response.json()
