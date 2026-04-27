
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_status():
    r = client.get("/api/v1/status")
    assert r.status_code in [200,401]
