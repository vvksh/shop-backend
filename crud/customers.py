from sqlalchemy.orm import Session
from sqlalchemy import func, and_
from models import Customer, Order
from schemas import CustomerCreate, CustomerUpdate
from typing import List, Optional
from datetime import date

def create_customer(db: Session, customer: CustomerCreate) -> Customer:
    db_customer = Customer(**customer.dict())
    db.add(db_customer)
    db.commit()
    db.refresh(db_customer)
    return db_customer

def get_customer(db: Session, customer_id: str) -> Optional[Customer]:
    return db.query(Customer).filter(Customer.customer_id == customer_id).first()

def get_customers(db: Session, skip: int = 0, limit: int = 100) -> List[Customer]:
    return db.query(Customer).offset(skip).limit(limit).all()

def update_customer(db: Session, customer_id: str, customer: CustomerUpdate) -> Optional[Customer]:
    db_customer = get_customer(db, customer_id)
    if db_customer:
        update_data = customer.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_customer, field, value)
        db.commit()
        db.refresh(db_customer)
    return db_customer

def delete_customer(db: Session, customer_id: str) -> bool:
    db_customer = get_customer(db, customer_id)
    if db_customer:
        db.delete(db_customer)
        db.commit()
        return True
    return False

def get_customer_analytics(db: Session, customer_id: str):
    """Get customer analytics including order history and revenue"""
    customer = get_customer(db, customer_id)
    if not customer:
        return None
    
    # Get order statistics
    orders = db.query(Order).filter(Order.customer_id == customer_id).all()
    
    if not orders:
        return {
            "customer_id": customer_id,
            "total_orders": 0,
            "total_revenue": 0,
            "avg_order_value": 0,
            "first_order_date": None,
            "last_order_date": None
        }
    
    total_revenue = sum(order.revenue for order in orders)
    order_dates = [order.order_date for order in orders]
    
    return {
        "customer_id": customer_id,
        "total_orders": len(orders),
        "total_revenue": float(total_revenue),
        "avg_order_value": float(total_revenue / len(orders)),
        "first_order_date": min(order_dates),
        "last_order_date": max(order_dates)
    }

def get_customers_by_region(db: Session, region: str) -> List[Customer]:
    return db.query(Customer).filter(Customer.region == region).all()

def get_repeat_customers(db: Session) -> List[Customer]:
    return db.query(Customer).filter(Customer.is_repeat_customer == True).all()

def get_customers_by_acquisition_channel(db: Session, channel: str) -> List[Customer]:
    return db.query(Customer).filter(Customer.acquisition_channel == channel).all() 
