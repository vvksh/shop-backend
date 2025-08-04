from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from database import get_db
from crud import customers as crud_customers
from schemas import Customer, CustomerCreate, CustomerUpdate

router = APIRouter(prefix="/customers", tags=["customers"])

@router.post("/", response_model=Customer)
def create_customer(customer: CustomerCreate, db: Session = Depends(get_db)):
    """Create a new customer"""
    db_customer = crud_customers.get_customer(db, customer_id=customer.customer_id)
    if db_customer:
        raise HTTPException(status_code=400, detail="Customer already registered")
    return crud_customers.create_customer(db=db, customer=customer)

@router.get("/", response_model=List[Customer])
def read_customers(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Get list of customers with pagination"""
    customers = crud_customers.get_customers(db, skip=skip, limit=limit)
    return customers

@router.get("/{customer_id}", response_model=Customer)
def read_customer(customer_id: str, db: Session = Depends(get_db)):
    """Get a specific customer by ID"""
    db_customer = crud_customers.get_customer(db, customer_id=customer_id)
    if db_customer is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    return db_customer

@router.put("/{customer_id}", response_model=Customer)
def update_customer(
    customer_id: str, 
    customer: CustomerUpdate, 
    db: Session = Depends(get_db)
):
    """Update a customer"""
    db_customer = crud_customers.update_customer(db, customer_id=customer_id, customer=customer)
    if db_customer is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    return db_customer

@router.delete("/{customer_id}")
def delete_customer(customer_id: str, db: Session = Depends(get_db)):
    """Delete a customer"""
    success = crud_customers.delete_customer(db, customer_id=customer_id)
    if not success:
        raise HTTPException(status_code=404, detail="Customer not found")
    return {"message": "Customer deleted successfully"}

@router.get("/{customer_id}/analytics")
def get_customer_analytics(customer_id: str, db: Session = Depends(get_db)):
    """Get customer analytics including order history and revenue"""
    analytics = crud_customers.get_customer_analytics(db, customer_id=customer_id)
    if analytics is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    return analytics

@router.get("/region/{region}", response_model=List[Customer])
def get_customers_by_region(region: str, db: Session = Depends(get_db)):
    """Get customers by region"""
    customers = crud_customers.get_customers_by_region(db, region=region)
    return customers

@router.get("/repeat-customers/", response_model=List[Customer])
def get_repeat_customers(db: Session = Depends(get_db)):
    """Get all repeat customers"""
    customers = crud_customers.get_repeat_customers(db)
    return customers

@router.get("/acquisition-channel/{channel}", response_model=List[Customer])
def get_customers_by_acquisition_channel(channel: str, db: Session = Depends(get_db)):
    """Get customers by acquisition channel"""
    customers = crud_customers.get_customers_by_acquisition_channel(db, channel=channel)
    return customers 
