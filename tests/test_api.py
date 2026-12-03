from fastapi.testclient import TestClient

from school_feedback.api import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_upload_rejects_non_csv():
    response = client.post(
        "/feedback/upload",
        files={"file": ("notes.txt", b"hello", "text/plain")},
    )
    assert response.status_code == 400


def test_upload_and_summary():
    csv_content = b"feedback_id,comment\n1,The toilets are dirty and need soap\n2,The bus is late\n"
    response = client.post(
        "/feedback/upload",
        files={"file": ("survey.csv", csv_content, "text/csv")},
    )
    assert response.status_code == 200
    assert response.json()["rows"] == 2

    summary = client.get("/analysis/summary")
    assert summary.status_code == 200
    assert summary.json()["usable_comments"] == 2
    counts = {item["theme"]: item["count"] for item in summary.json()["themes"]}
    assert counts["Sanitation"] == 1
    assert counts["Transport"] == 1


def test_visual_report_after_upload():
    csv_content = b"comment\nThe library has more books\n"
    client.post("/feedback/upload", files={"file": ("survey.csv", csv_content, "text/csv")})
    response = client.get("/reports/visual")
    assert response.status_code == 200
    assert response.headers["content-type"].startswith("image/png")
