from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class Employee(Base):
    __tablename__= "employees"
    id = Column(Integer, primary_key=True, nullable=False)
    name = Column(String(50), nullable=False)
    department_id = Column(Integer, ForeignKey("departments.id"), nullable=True)
    salary = Column(Integer,nullable=True)
    department = relationship("Department", back_populates="employees")
    email = Column(String(50), nullable=True, unique=True)

class Department(Base):
    __tablename__="departments"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=False, unique=True)
    employees = relationship("Employee", back_populates="department")

class User(Base):
    __tablename__="users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    role = Column(String(20), nullable=False, default="user")