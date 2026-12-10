from pydantic import BaseModel, ConfigDict, Field, field_validator
from typing import Literal

class EmployeeAdd(BaseModel):
    name: str = Field(min_length=4,max_length=100)
    department: Literal["IT", "HR", "Finance", "Sales"] | None = None
    salary: int | None = Field(None)

    @field_validator("name")
    @classmethod
    def name_not_null(cls,value):
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Name cannot be empty")
        return cleaned
    model_config = ConfigDict(from_attributes=True)

class EmployeeRead(BaseModel):
    id: int
    name: str
    department: str
    salary: int | None

class EmployeeUpdate(BaseModel):
    name: str | None = Field(None, min_length=4, max_length=100)
    department: str|None = Field(None, min_length=1, max_length=100)
    salary: int|None

class DepartmentAdd(BaseModel):
    name: str = Field(min_length=3, max_length=50)

class DepartmentRead(BaseModel):
    id: int
    name: str