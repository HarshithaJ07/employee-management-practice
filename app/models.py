from sqlalchemy import Column, Integer, String, ForeignKey

from app.database import Base


class Employee(Base):
    __tablename__= "employees"
    id = Column(Integer, primary_key=True, nullable=False)
    name = Column(String(50), nullable=False)
    department_id = Column(Integer, ForeignKey("departments.id"), nullable=True)
    salary = Column(Integer,nullable=True)

class Department(Base):
    __tablename__="departments"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=True, unique=True)