import logging

from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session

from models.department_model import Department
from models.employee_model import Employee
from schemas.department_schema import DepartmentCreate, DepartmentUpdate

logger = logging.getLogger(__name__)


def create_department(request: DepartmentCreate, db: Session):
    try:
        employee = (
            db.query(Employee)
            .filter(Employee.employee_id == request.employee_id)
            .first()
        )
        if employee is None:
            raise HTTPException(
                status_code=404,
                detail=f"Employee with ID {request.employee_id} does not exist",
            )

        department = Department(
            department_name=request.department_name,
            location=request.location,
            employee_id=request.employee_id,
        )

        db.add(department)
        db.commit()
        db.refresh(department)
        return department

    except HTTPException:
        raise
    except IntegrityError as exc:
        db.rollback()
        logger.exception("Integrity error while creating department")
        raise HTTPException(
            status_code=409,
            detail="Department conflicts with existing data",
        ) from exc
    except SQLAlchemyError as exc:
        db.rollback()
        logger.exception("Database error while creating department")
        raise HTTPException(
            status_code=500,
            detail="Unable to create department due to a database error",
        ) from exc


def get_all_departments(db: Session):
    try:
        return db.query(Department).all()
    except SQLAlchemyError as exc:
        logger.exception("Database error while retrieving departments")
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve departments due to a database error",
        ) from exc


def get_department_by_id(department_id: int, db: Session):
    try:
        department = (
            db.query(Department)
            .filter(Department.department_id == department_id)
            .first()
        )
        if department is None:
            raise HTTPException(
                status_code=404,
                detail=f"Department with ID {department_id} does not exist",
            )
        return department
    except HTTPException:
        raise
    except SQLAlchemyError as exc:
        logger.exception("Database error while retrieving department")
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve department due to a database error",
        ) from exc


def update_department(department_id: int, request: DepartmentUpdate, db: Session):
    try:
        department = (
            db.query(Department)
            .filter(Department.department_id == department_id)
            .first()
        )
        if department is None:
            raise HTTPException(
                status_code=404,
                detail=f"Department with ID {department_id} does not exist",
            )

        changes = request.model_dump(exclude_unset=True)
        if "employee_id" in changes:
            employee = (
                db.query(Employee)
                .filter(Employee.employee_id == changes["employee_id"])
                .first()
            )
            if employee is None:
                raise HTTPException(
                    status_code=404,
                    detail=f"Employee with ID {changes['employee_id']} does not exist",
                )

        for field, value in changes.items():
            setattr(department, field, value)

        db.commit()
        db.refresh(department)
        return department
    except HTTPException:
        db.rollback()
        raise
    except IntegrityError as exc:
        db.rollback()
        logger.exception("Integrity error while updating department")
        raise HTTPException(
            status_code=409,
            detail="Department conflicts with existing data",
        ) from exc
    except SQLAlchemyError as exc:
        db.rollback()
        logger.exception("Database error while updating department")
        raise HTTPException(
            status_code=500,
            detail="Unable to update department due to a database error",
        ) from exc


def delete_department(department_id: int, db: Session):
    try:
        department = (
            db.query(Department)
            .filter(Department.department_id == department_id)
            .first()
        )
        if department is None:
            raise HTTPException(
                status_code=404,
                detail=f"Department with ID {department_id} does not exist",
            )
        db.delete(department)
        db.commit()
        return True
    except HTTPException:
        db.rollback()
        raise
    except SQLAlchemyError as exc:
        db.rollback()
        logger.exception("Database error while deleting department")
        raise HTTPException(
            status_code=500,
            detail="Unable to delete department due to a database error",
        ) from exc