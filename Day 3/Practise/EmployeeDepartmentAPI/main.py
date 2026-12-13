from fastapi import FastAPI, Path, Response, status
from sqlalchemy.exc import SQLAlchemyError
from config.database import Base, engine, SessionLocal
import logger
from schemas.employee_schema import EmployeeCreate, EmployeeUpdate, EmployeeResponse
from schemas.department_schema import (
    DepartmentCreate,
    DepartmentUpdate,
    DepartmentResponse,
)
from services import employee_service, department_service

# Create database table
try:

    Base.metadata.create_all(bind=engine)
    logger.info("Database table created succesfully")
except SQLAlchemyError:
    logger.error("Unable to initialise database table")
    raise


# CREATE FAstAPI application
app = FastAPI(
    title="Employee Department Management API",
    description="Welcome to the API page ",
    version="1.0.0"
)

# application end point

@app.get("/", tags=["Application"])
def home():
    return{
        "message": "Welcome to Employee Department Management API"
    }
    



# Employee Endpoints
@app.post(
    "/employees",
    response_model=EmployeeResponse,
    status_code=201,
    tags=["Employees"]
)

def create_employee(request: EmployeeCreate):
    db = SessionLocal()
    try:
        return employee_service.create_employee(request, db)
    finally:
        db.close()


@app.get("/employees", response_model=list[EmployeeResponse], tags=["Employees"])
def get_all_employees():
    db = SessionLocal()
    try:
        return employee_service.get_all_employees(db)
    finally:
        db.close()


@app.get("/employees/{employee_id}", response_model=EmployeeResponse, tags=["Employees"])
def get_employee(employee_id: int = Path(gt=0, description="ID of the employee")):
    db = SessionLocal()
    try:
        return employee_service.get_employee_by_id(employee_id, db)
    finally:
        db.close()


@app.put("/employees/{employee_id}", response_model=EmployeeResponse, tags=["Employees"])
def update_employee(
    request: EmployeeUpdate,
    employee_id: int = Path(gt=0, description="ID of the employee"),
):
    db = SessionLocal()
    try:
        return employee_service.update_employee(employee_id, request, db)
    finally:
        db.close()


@app.delete(
    "/employees/{employee_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    tags=["Employees"],
)
def delete_employee(employee_id: int = Path(gt=0, description="ID of the employee")):
    db = SessionLocal()
    try:
        employee_service.delete_employee(employee_id, db)
        return Response(status_code=status.HTTP_204_NO_CONTENT)
    finally:
        db.close()


# Department Endpoints
@app.post(
    "/departments",
    response_model=DepartmentResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["Departments"],
)
def create_department(request: DepartmentCreate):
    db = SessionLocal()
    try:
        department = department_service.create_department(request, db)
        return DepartmentResponse.model_validate(department)
    finally:
        db.close()


@app.get("/departments", response_model=list[DepartmentResponse], tags=["Departments"])
def get_all_departments():
    db = SessionLocal()
    try:
        return department_service.get_all_departments(db)
    finally:
        db.close()


@app.get(
    "/departments/{department_id}",
    response_model=DepartmentResponse,
    tags=["Departments"],
)
def get_department(
    department_id: int = Path(gt=0, description="ID of the department"),
):
    db = SessionLocal()
    try:
        return department_service.get_department_by_id(department_id, db)
    finally:
        db.close()


@app.put(
    "/departments/{department_id}",
    response_model=DepartmentResponse,
    tags=["Departments"],
)
def update_department(
    request: DepartmentUpdate,
    department_id: int = Path(gt=0, description="ID of the department"),
):
    db = SessionLocal()
    try:
        return department_service.update_department(department_id, request, db)
    finally:
        db.close()


@app.delete(
    "/departments/{department_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    tags=["Departments"],
)
def delete_department(
    department_id: int = Path(gt=0, description="ID of the department"),
):
    db = SessionLocal()
    try:
        department_service.delete_department(department_id, db)
        return Response(status_code=status.HTTP_204_NO_CONTENT)
    finally:
        db.close()