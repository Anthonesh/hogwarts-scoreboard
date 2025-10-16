from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.schemas.school import SchoolOut
from app.services.school_service import SchoolService
from app.repository.school_repository import SchoolRepository

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

router = APIRouter()

@router.get("/", response_model=list[SchoolOut])
def read_scores(db: Session = Depends(get_db)):
    service = SchoolService(SchoolRepository(db))
    return service.get_scores()

@router.post("/{school_name}/add", response_model=SchoolOut)
def add_points(school_name: str, points: int, db: Session = Depends(get_db)):
    service = SchoolService(SchoolRepository(db))
    school = service.add_points(school_name, points)
    if not school:
        raise HTTPException(status_code=404, detail="School not found")
    return school

@router.post("/{school_name}/remove", response_model=SchoolOut)
def remove_points(school_name: str, points: int, db: Session = Depends(get_db)):
    service = SchoolService(SchoolRepository(db))
    school = service.remove_points(school_name, points)
    if not school:
        raise HTTPException(status_code=404, detail="School not found")
    return school