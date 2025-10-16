from sqlalchemy.orm import Session
from app.models.school import School

class SchoolRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(School).all()

    def get_by_name(self, name: str):
        return self.db.query(School).filter(School.name == name).first()

    def add_points(self, name: str, points: int):
        school = self.get_by_name(name)
        if school:
            school.points += points
            self.db.commit()
            self.db.refresh(school)
            return school
        return None

    def remove_points(self, name: str, points: int):
        school = self.get_by_name(name)
        if school:
            school.points = max(0, school.points - points)
            self.db.commit()
            self.db.refresh(school)
            return school
        return None

    def create_school(self, name: str):
        school = School(name=name, points=0)
        self.db.add(school)
        self.db.commit()
        self.db.refresh(school)
        return school