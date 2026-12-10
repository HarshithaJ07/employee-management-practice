
from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Department
from app.schemas import DepartmentRead, DepartmentAdd


router = APIRouter(prefix="/departments", tags=["Department"])

@router.get("/", response_model=list[DepartmentRead])
def get_departments( db: Session = Depends(get_db)):
    department = db.scalars(select(Department)).all()
    return department

@router.post("/",response_model=DepartmentRead, status_code=201)
def add_employee(department: DepartmentAdd, db: Session = Depends(get_db)):
    new_department = Department(**department.model_dump())
    db.add(new_department)
    db.commit()
    db.refresh(new_department)
    return new_department
