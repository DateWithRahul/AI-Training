from fastapi import FastAPI, HTTPException, Depends, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from config.database import Base, engine, get_db
from models.customer_model import Customer
from schemas.customer_schema import (
    CustomerCreate,
    CustomerUpdate,
    CustomerResponse
)
from services import customer_service as service

app = FastAPI(
    title="Coforge Customer Management API",
    version="1.0.0",
)

# Create database tables
Base.metadata.create_all(bind=engine)


# Home route
@app.get("/")
def home():
    return {"message": "welcome to Coforge Customer Management API"}


# 1. Get all customers
@app.get("/customers", response_model=list[CustomerResponse])
def get_all_customers(db: Session = Depends(get_db)):
    return service.GetAllCustomers(db)


# 2. Get customer by ID
@app.get("/customers/{customer_id}", response_model=CustomerResponse)
def get_customer_by_id(customer_id: int, db: Session = Depends(get_db)):
    customer = service.GetCustomerById(db, customer_id)
    if not customer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Customer with ID {customer_id} not found"
        )
    return customer


# 3. Add a new customer
@app.post("/customers", response_model=CustomerResponse, status_code=status.HTTP_201_CREATED)
def add_customer(customer: CustomerCreate, db: Session = Depends(get_db)):
    try:
        return service.AddCustomer(db, customer)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Customer with this email already exists or violates database constraints."
        )


# 4. Update an existing customer
@app.put("/customers/{customer_id}", response_model=CustomerResponse)
def update_customer(customer_id: int, customer: CustomerUpdate, db: Session = Depends(get_db)):
    try:
        updated_customer = service.UpdateCustomer(db, customer_id, customer)
        if not updated_customer:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Customer with ID {customer_id} not found"
            )
        return updated_customer
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Update failed due to duplicate email or database constraint."
        )


# 5. Delete a customer
@app.delete("/customers/{customer_id}", response_model=CustomerResponse)
def delete_customer(customer_id: int, db: Session = Depends(get_db)):
    deleted_customer = service.DeleteCustomer(db, customer_id)
    if not deleted_customer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Customer with ID {customer_id} not found"
        )
    return deleted_customer
