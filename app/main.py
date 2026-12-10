

from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import select, text
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app.models import Employee
from app.routers import employees
from app.schemas import EmployeeRead, EmployeeAdd, EmployeeUpdate

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Employee API")

app.include_router(employees.router)

@app.get("/")
def root():
    return {"Message": "Employee API"}