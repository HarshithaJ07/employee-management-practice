from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Employee
from app.schemas import EmployeeAdd, EmployeeRead, EmployeeUpdate

router = APIRouter(prefix="/employees", tags=["Employees"])

@router.get("/", response_model=list[EmployeeRead])
def get_Employees(page: int = 1, limit: int=10,department: str|None = None ,db: Session =  Depends(get_db)):
    offset = (page-1)*limit
    stmt = select(Employee)
    if department:
        stmt = stmt.where(Employee.department==department)
    stmt = stmt = stmt.order_by(Employee.id).offset(offset).limit(limit)           # ✅
    return  db.scalars(stmt).all()

@router.get("/{employee_id}", response_model=EmployeeRead)
def get_employee_by_id(employee_id: int, db: Session = Depends(get_db)):
    employee = db.scalar(select(Employee).where(Employee.id == employee_id))
    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee with this ID dosent exists"
        )
    return employee

@router.post("/",response_model=EmployeeRead, status_code=201)
def add_employee(employee: EmployeeAdd, db: Session = Depends(get_db)):
    new_employee = Employee(**employee.model_dump())
    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)
    return new_employee

@router.delete("/{id}")
def delete_employee(id: int, db: Session = Depends(get_db)):
    employee = db.scalar(select(Employee).where(Employee.id ==  id))
    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not Found"
        )
    db.delete(employee)
    db.commit()
    return {"Message": "Employee Record Deleted"}

@router.put("/{id}", response_model=EmployeeRead)
def update_employee(id: int, employee_data: EmployeeAdd, db: Session = Depends(get_db)):
    employee = db.scalar(select(Employee).where(Employee.id == id))
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")

    employee.name = employee_data.name
    employee.department = employee_data.department
    employee.salary = employee_data.salary

    db.commit()
    db.refresh(employee)
    return employee

@router.patch("/{id}", response_model=EmployeeRead)
def partial_update_employee(id: int, employee_data: EmployeeUpdate, db: Session = Depends(get_db)):
    employee = db.scalar(select(Employee).where(Employee.id==id))
    if not employee:
        raise HTTPException(
            status_code=404,
            detail = "User not found"
        )
    update_data = employee_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(employee, key, value)
    db.commit()
    db.refresh(employee)
    return employee