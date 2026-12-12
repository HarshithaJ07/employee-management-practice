

from fastapi import Depends, FastAPI

from app.database import Base, engine, get_db
from app.routers import employees, departments


app = FastAPI(title="Employee API")

app.include_router(employees.router)

app.include_router(departments.router)

from app.routers import auth, departments, employees
app.include_router(auth.router)

@app.get("/")
def root():
    return {"Message": "Employee API"}
