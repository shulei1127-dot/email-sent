from uuid import uuid4

import pytest
from fastapi.testclient import TestClient


def _build_payload(refs: dict[str, int]) -> dict[str, object]:
    report_no = f"RPT-T-{uuid4().hex[:10].upper()}"
    return {
        "report_no": report_no,
        "title": "Regression Report",
        "customer_id": refs["customer_id"],
        "device_id": refs["device_id"],
        "inspector_id": refs["inspector_id"],
        "inspection_date": "2026-03-10",
        "status": "uploaded",
        "file_path": f"/tmp/{report_no}.pdf",
        "notes": "metadata only",
    }


def test_create_report_success(client: TestClient, seeded_refs: dict[str, int]) -> None:
    payload = _build_payload(seeded_refs)

    response = client.post("/api/v1/reports", json=payload)

    assert response.status_code == 201
    data = response.json()
    assert data["id"] > 0
    assert data["report_no"] == payload["report_no"]
    assert data["title"] == payload["title"]
    assert data["customer_id"] == payload["customer_id"]
    assert data["device_id"] == payload["device_id"]
    assert data["inspector_id"] == payload["inspector_id"]
    assert data["file_path"] == payload["file_path"]


def test_list_reports_contains_created_report(client: TestClient, seeded_refs: dict[str, int]) -> None:
    payload = _build_payload(seeded_refs)
    create_response = client.post("/api/v1/reports", json=payload)
    assert create_response.status_code == 201

    list_response = client.get("/api/v1/reports", params={"limit": 20, "offset": 0})
    assert list_response.status_code == 200
    items = list_response.json()
    assert any(item["report_no"] == payload["report_no"] for item in items)


def test_get_report_detail_by_id(client: TestClient, seeded_refs: dict[str, int]) -> None:
    payload = _build_payload(seeded_refs)
    create_response = client.post("/api/v1/reports", json=payload)
    assert create_response.status_code == 201
    created = create_response.json()

    detail_response = client.get(f"/api/v1/reports/{created['id']}")
    assert detail_response.status_code == 200
    detail = detail_response.json()
    assert detail["id"] == created["id"]
    assert detail["report_no"] == payload["report_no"]
    assert detail["title"] == payload["title"]


def test_create_report_with_duplicate_report_no_returns_conflict(
    client: TestClient, seeded_refs: dict[str, int]
) -> None:
    payload = _build_payload(seeded_refs)
    first = client.post("/api/v1/reports", json=payload)
    assert first.status_code == 201

    second = client.post("/api/v1/reports", json=payload)
    assert second.status_code == 409
    assert "already exists" in second.json()["detail"]


@pytest.mark.parametrize("missing_field", ["customer_id", "device_id", "inspector_id"])
def test_create_report_with_missing_dependency_returns_bad_request(
    client: TestClient, seeded_refs: dict[str, int], missing_field: str
) -> None:
    payload = _build_payload(seeded_refs)
    payload[missing_field] = 999999

    response = client.post("/api/v1/reports", json=payload)

    assert response.status_code == 400
    assert "not found" in response.json()["detail"]


def test_submit_ai_review_mock_updates_report_status(client: TestClient, seeded_refs: dict[str, int]) -> None:
    payload = _build_payload(seeded_refs)
    create_response = client.post("/api/v1/reports", json=payload)
    assert create_response.status_code == 201
    created = create_response.json()

    detail_before = client.get(f"/api/v1/reports/{created['id']}")
    assert detail_before.status_code == 200
    before_data = detail_before.json()
    assert before_data["ai_review_status"] == "pending"
    assert before_data["ai_review_result"] is None

    submit_response = client.post(f"/api/v1/ai-review/reports/{created['id']}/submit")
    assert submit_response.status_code == 200
    submit_data = submit_response.json()
    assert submit_data["id"] == created["id"]
    assert submit_data["ai_review_status"] == "reviewed"
    assert "mocked" in submit_data["ai_review_result"]

    detail_after = client.get(f"/api/v1/reports/{created['id']}")
    assert detail_after.status_code == 200
    after_data = detail_after.json()
    assert after_data["ai_review_status"] == "reviewed"
    assert "mocked" in after_data["ai_review_result"]


def test_send_email_mock_updates_report_status(client: TestClient, seeded_refs: dict[str, int]) -> None:
    payload = _build_payload(seeded_refs)
    create_response = client.post("/api/v1/reports", json=payload)
    assert create_response.status_code == 201
    created = create_response.json()

    detail_before = client.get(f"/api/v1/reports/{created['id']}")
    assert detail_before.status_code == 200
    before_data = detail_before.json()
    assert before_data["email_send_status"] == "pending"
    assert before_data["email_send_result"] is None

    send_response = client.post(f"/api/v1/email/reports/{created['id']}/send", json={})
    assert send_response.status_code == 200
    send_data = send_response.json()
    assert send_data["id"] == created["id"]
    assert send_data["email_send_status"] == "sent"
    assert "mocked" in send_data["email_send_result"]

    detail_after = client.get(f"/api/v1/reports/{created['id']}")
    assert detail_after.status_code == 200
    after_data = detail_after.json()
    assert after_data["email_send_status"] == "sent"
    assert "mocked" in after_data["email_send_result"]
