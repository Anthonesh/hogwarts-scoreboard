from fastapi import FastAPI
from app.core.database import Base, engine
from app.api.v1 import api_router
from app.services.school_service import SchoolService
from app.repository.school_repository import SchoolRepository
from app.core.database import SessionLocal

app = FastAPI(
    title="Hogwarts Scoreboard",
    description="API pour compter les points des écoles IA.",
    version="1.0.0",
)

Base.metadata.create_all(bind=engine)

@app.on_event("startup")
def startup_event():
    db = SessionLocal()
    service = SchoolService(SchoolRepository(db))
    service.initialize_schools()
    db.close()

app.include_router(api_router, prefix="/api/v1")