from sqlalchemy import Column, Integer, String

from app.database import Base


class Employee(Base):
    __tablename__= "employees"
    id = Column(Integer, primary_key=True, nullable=False)
    name = Column(String(50), nullable=False)
    department = Column(String(50), nullable=False)
    salary = Column(Integer,nullable=True)