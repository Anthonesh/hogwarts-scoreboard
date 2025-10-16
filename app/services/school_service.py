from app.repository.school_repository import SchoolRepository

SCHOOL_NAMES = ["GPT-aigle", "Geminiard", "Copiloufle", "Mistralor"]

class SchoolService:
    def __init__(self, repository: SchoolRepository):
        self.repository = repository

    def initialize_schools(self):
        for name in SCHOOL_NAMES:
            if not self.repository.get_by_name(name):
                self.repository.create_school(name)

    def get_scores(self):
        return self.repository.get_all()

    def add_points(self, name: str, points: int):
        return self.repository.add_points(name, points)

    def remove_points(self, name: str, points: int):
        return self.repository.remove_points(name, points)