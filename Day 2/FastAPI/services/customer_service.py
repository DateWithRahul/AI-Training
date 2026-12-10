from sqlalchemy.orm import Session
from models.customer_model import Customer


# 1. Get all customers
def GetAllCustomers(db: Session):
    return db.query(Customer).all()


# 2. Get customer by id
def GetCustomerById(db: Session, customerId: int):
    return db.query(Customer).filter(
        Customer.CustomerId == customerId
    ).first()


# 3. Add Customer
def AddCustomer(db: Session, customer):
    new_customer = Customer(**customer.model_dump())

    db.add(new_customer)
    db.commit()
    db.refresh(new_customer)

    return new_customer


# 4. Delete customer
def DeleteCustomer(db: Session, customerId: int):
    customer = GetCustomerById(db, customerId)

    if customer is None:
        return None

    db.delete(customer)
    db.commit()

    return customer


# 5. Update Customer
def UpdateCustomer(db: Session, customerId: int, customer):
    existing_customer = GetCustomerById(db, customerId)

    if existing_customer is None:
        return None

    existing_customer.CustomerName = customer.CustomerName
    existing_customer.CustomerEmail = customer.CustomerEmail
    existing_customer.CustomerAge = customer.CustomerAge
    existing_customer.CustomerGender = customer.CustomerGender

    db.commit()
    db.refresh(existing_customer)

    return existing_customer
