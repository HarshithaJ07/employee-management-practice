

from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import select, text
from sqlalchemy.orm import Session

from app import models
from app.database import Base, engine, get_db
from app.models import Employee
from app.schemas import EmployeeRead

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Employee API")

@app.get("/")
def root():
    return {"Message": "Employee API"}

@app.get("/employees", response_model=list[EmployeeRead])
def get_Employees(db: Session =  Depends(get_db)):
    employee = db.scalars(select(Employee)).all()
    return employee

@app.get("/employees/{employee_id}", response_model=EmployeeRead)
def get_employee_by_id(employee_id: int, db: Session = Depends(get_db)):
    employee = db.scalar(select(Employee).where(Employee.id == employee_id))
    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee with this ID dosent exists"
        )
    return employee