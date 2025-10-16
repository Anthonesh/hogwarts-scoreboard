from pydantic import BaseModel

class SchoolBase(BaseModel):
    name: str

class SchoolCreate(SchoolBase):
    pass

class SchoolUpdate(BaseModel):
    points: int

class SchoolOut(SchoolBase):
    points: int

    model_config = dict(from_attributes=True)