# it represents the exact structure of employees table in the database
from dataclasses import dataclass

@dataclass
class EmployeeModel:
    id: int
    name: str
    email: str
    department:str
    salary: float

