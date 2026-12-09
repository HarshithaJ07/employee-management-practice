from pydantic import BaseModel, ConfigDict, Field

class EmployeeAdd(BaseModel):
    name: str = Field(min_length=4,max_length=100)
    department: str =  Field(min_length=1, max_length=100)
    salary: int | None = Field(None)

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