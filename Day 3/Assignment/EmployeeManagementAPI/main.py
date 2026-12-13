# exposing our service functions as HTTP routes and returns proper status codes(201,404,409,204)

from fastapi import FastAPI, HTTPException, status
from typing import List 

from config.database import APP_NAME
from schemas.employee_schema import EmployeeCreate, EmployeeUpdate, EmployeeResponse

from services  import employee_service

app = FastAPI(title=APP_NAME)

@app.post("/employees", response_model=EmployeeResponse, status_code=status.HTTP_201_CREATED)
def add_employee(employee: EmployeeCreate): 
    created = employee_service.create_employee(employee)
    if created is None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail = "An employee with this email already exists."
        )
    return created


@app.get("/employeed", response_model=List[EmployeeResponse])
def list_employees():
    return employee_service.get_all_employees()

@app.get("/employees/{employee_id}", response_model=EmployeeResponse)
def get_employee(employee_id: int):
    emp = employee_service.get_employee_by_id(employee_id)
    if not emp:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Employee with ID {employee_id} not found."
        )
    return emp


@app.put("/employees/{employee_id}", response_model=EmployeeResponse)
def edit_employee(employee_id: int, employee:EmployeeUpdate):
    result = employee_service.update_employee(employee_id, employee)
    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail = f"Employee with ID {employee_id} not found."
        )
    if result == "CONFLICT":
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email is already used by another employee." 
        )
    
    if result == "CONFLICT":
        raise HTTPException(
          status_code=status.HTTP_409_CONFLICT,
          detail="Email is already used by another employee."  
        )
    return result

@app.delete("/employees/{employee_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_employee(employee_id: int):
    deleted = employee_service.delete_employee(employee_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Employee with ID {employee_id} not found."
        )
    return None

