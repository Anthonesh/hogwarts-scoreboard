from app.services.school_service import SchoolService
from app.repository.school_repository import SchoolRepository

def test_initialize_schools(db_session):
    repo = SchoolRepository(db_session)
    service = SchoolService(repo)
    service.initialize_schools()
    schools = repo.get_all()
    names = [s.name for s in schools]
    assert set(["GPT-aigle", "Geminiard", "Copiloufle", "Mistralor"]).issubset(set(names))

def test_add_remove_points(db_session):
    repo = SchoolRepository(db_session)
    repo.create_school("TestSchoolService")
    service = SchoolService(repo)
    service.add_points("TestSchoolService", 42)
    school = repo.get_by_name("TestSchoolService")
    assert school.points == 42
    service.remove_points("TestSchoolService", 2)
    school = repo.get_by_name("TestSchoolService")
    assert school.points == 40