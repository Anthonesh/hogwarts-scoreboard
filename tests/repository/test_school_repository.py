from app.repository.school_repository import SchoolRepository
from app.models.school import School

def test_create_and_get_school(db_session):
    repo = SchoolRepository(db_session)
    school = repo.create_school("TestSchool")
    assert school.name == "TestSchool"
    found = repo.get_by_name("TestSchool")
    assert found.id == school.id

def test_add_and_remove_points(db_session):
    repo = SchoolRepository(db_session)
    repo.create_school("TestSchool2")
    repo.add_points("TestSchool2", 15)
    school = repo.get_by_name("TestSchool2")
    assert school.points == 15
    repo.remove_points("TestSchool2", 5)
    school = repo.get_by_name("TestSchool2")
    assert school.points == 10