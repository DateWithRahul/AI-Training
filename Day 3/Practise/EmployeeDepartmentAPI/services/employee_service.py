import logging

from fastapi import HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from models.employee_model import Employee
from schemas.employee_schema import EmployeeCreate, EmployeeUpdate

logger = logging.getLogger(__name__)


def create_employee(request: EmployeeCreate, db: Session):
    try:
        existing_employee = (
            db.query(Employee).filter(Employee.email == request.email).first()
        )
        if existing_employee:
            raise HTTPException(
                status_code=409, detail="Employee email already exists"
            )

        employee = Employee(
            employee_name=request.employee_name,
            email=request.email,
            salary=request.salary,
            city=request.city,
        )

        db.add(employee)
        db.commit()
        db.refresh(employee)

        return employee

    except HTTPException:
        # Let our intentional 409 pass through untouched
        raise

    except IntegrityError as e:
        db.rollback()
        logger.exception("Integrity error while creating employee")
        raise HTTPException(
            status_code=409, detail="Employee conflicts with existing data"
        ) from e

    except SQLAlchemyError as e:
        db.rollback()
        logger.exception("Database error while creating employee")
        raise HTTPException(
            status_code=500, detail="Unable to create employee due to a database error"
        ) from e


def get_all_employees(db: Session):
    try:
        return db.query(Employee).all()
    except SQLAlchemyError as exc:
        logger.exception("Database error while retrieving employees")
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve employees due to a database error",
        ) from exc


def get_employee_by_id(employee_id: int, db: Session):
    try:
        employee = db.query(Employee).filter(Employee.employee_id == employee_id).first()
        if employee is None:
            raise HTTPException(
                status_code=404,
                detail=f"Employee with ID {employee_id} does not exist",
            )
        return employee
    except HTTPException:
        raise
    except SQLAlchemyError as exc:
        logger.exception("Database error while retrieving employee")
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve employee due to a database error",
        ) from exc


def update_employee(employee_id: int, request: EmployeeUpdate, db: Session):
    try:
        employee = db.query(Employee).filter(Employee.employee_id == employee_id).first()
        if employee is None:
            raise HTTPException(
                status_code=404,
                detail=f"Employee with ID {employee_id} does not exist",
            )

        changes = request.model_dump(exclude_unset=True)
        if "email" in changes:
            existing = (
                db.query(Employee)
                .filter(Employee.email == changes["email"], Employee.employee_id != employee_id)
                .first()
            )
            if existing:
                raise HTTPException(
                    status_code=409,
                    detail="Employee email already exists",
                )

        for field, value in changes.items():
            setattr(employee, field, value)

        db.commit()
        db.refresh(employee)
        return employee
    except HTTPException:
        db.rollback()
        raise
    except IntegrityError as exc:
        db.rollback()
        logger.exception("Integrity error while updating employee")
        raise HTTPException(
            status_code=409,
            detail="Employee conflicts with existing data",
        ) from exc
    except SQLAlchemyError as exc:
        db.rollback()
        logger.exception("Database error while updating employee")
        raise HTTPException(
            status_code=500,
            detail="Unable to update employee due to a database error",
        ) from exc


def delete_employee(employee_id: int, db: Session):
    try:
        employee = db.query(Employee).filter(Employee.employee_id == employee_id).first()
        if employee is None:
            raise HTTPException(
                status_code=404,
                detail=f"Employee with ID {employee_id} does not exist",
            )
        db.delete(employee)
        db.commit()
        return True
    except HTTPException:
        db.rollback()
        raise
    except SQLAlchemyError as exc:
        db.rollback()
        logger.exception("Database error while deleting employee")
        raise HTTPException(
            status_code=500,
            detail="Unable to delete employee due to a database error",
        ) from exc
