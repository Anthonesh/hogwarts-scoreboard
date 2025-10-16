from fastapi.testclient import TestClient
from app.main import app
from app.core.database import SessionLocal
from app.models.school import School
from app.services.school_service import SchoolService
from app.repository.school_repository import SchoolRepository

client = TestClient(app)

def initialize_schools():
    db = SessionLocal()
    service = SchoolService(SchoolRepository(db))
    service.initialize_schools()
    db.close()

def reset_scores():
    db = SessionLocal()
    for school in db.query(School).all():
        school.points = 0
    db.commit()
    db.close()

def setup_function(function):
    initialize_schools()
    reset_scores()

def test_read_scores():
    response = client.get("/api/v1/scores/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 4

def test_add_points():
    response = client.post("/api/v1/scores/GPT-aigle/add?points=50")
    assert response.status_code == 200
    data = response.json()
    assert data["points"] == 50

def test_remove_points():
    client.post("/api/v1/scores/GPT-aigle/add?points=50")
    response = client.post("/api/v1/scores/GPT-aigle/remove?points=20")
    assert response.status_code == 200
    data = response.json()
    assert data["points"] == 30

def test_school_not_found():
    response = client.post("/api/v1/scores/UnknownSchool/add?points=10")
    assert response.status_code == 404