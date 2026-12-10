

from fastapi import Depends, FastAPI

from app.database import Base, engine, get_db
from app.routers import employees, departments

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Employee API")

app.include_router(employees.router)

app.include_router(departments.router)

@app.get("/")
def root():
    return {"Message": "Employee API"}
