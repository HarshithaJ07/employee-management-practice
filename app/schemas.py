from pydantic import BaseModel, ConfigDict

class EmployeeRead(BaseModel):
    id: int
    name: str
    department: str
    salary: int | None

    model_config = ConfigDict(from_attributes=True)

    