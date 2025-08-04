from sqlalchemy.orm import Session
from sqlalchemy import func, and_
from models import Order, OrderItem, ProductCatalog
from schemas import OrderCreate, OrderUpdate, OrderItemCreate
from typing import List, Optional
from datetime import date
from decimal import Decimal

def create_order(db: Session, order: OrderCreate) -> Order:
    # Create the order
    order_data = order.dict(exclude={'items'})
    db_order = Order(**order_data)
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    
    # Create order items if provided
    if order.items:
        for item in order.items:
            db_item = OrderItem(
                order_id=order.order_id,
                **item.dict()
            )
            db.add(db_item)
        db.commit()
        db.refresh(db_order)
    
    return db_order

def get_order(db: Session, order_id: str) -> Optional[Order]:
    return db.query(Order).filter(Order.order_id == order_id).first()

def get_orders(db: Session, skip: int = 0, limit: int = 100) -> List[Order]:
    return db.query(Order).offset(skip).limit(limit).all()

def get_orders_by_customer(db: Session, customer_id: str) -> List[Order]:
    return db.query(Order).filter(Order.customer_id == customer_id).all()

def get_orders_by_campaign(db: Session, campaign_name: str) -> List[Order]:
    return db.query(Order).filter(Order.campaign_name == campaign_name).all()

def update_order(db: Session, order_id: str, order: OrderUpdate) -> Optional[Order]:
    db_order = get_order(db, order_id)
    if db_order:
        update_data = order.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_order, field, value)
        db.commit()
        db.refresh(db_order)
    return db_order

def delete_order(db: Session, order_id: str) -> bool:
    db_order = get_order(db, order_id)
    if db_order:
        db.delete(db_order)
        db.commit()
        return True
    return False

def get_orders_by_date_range(db: Session, start_date: date, end_date: date) -> List[Order]:
    return db.query(Order).filter(
        and_(Order.order_date >= start_date, Order.order_date <= end_date)
    ).all()

def get_revenue_analytics(db: Session, start_date: date = None, end_date: date = None):
    """Get revenue analytics for a date range"""
    query = db.query(Order)
    
    if start_date and end_date:
        query = query.filter(and_(Order.order_date >= start_date, Order.order_date <= end_date))
    
    orders = query.all()
    
    if not orders:
        return {
            "total_revenue": 0,
            "total_orders": 0,
            "unique_customers": 0,
            "avg_order_value": 0
        }
    
    total_revenue = sum(order.revenue for order in orders)
    unique_customers = len(set(order.customer_id for order in orders))
    
    return {
        "total_revenue": float(total_revenue),
        "total_orders": len(orders),
        "unique_customers": unique_customers,
        "avg_order_value": float(total_revenue / len(orders))
    }

def get_monthly_revenue(db: Session, year: int):
    """Get monthly revenue breakdown for a year"""
    monthly_revenue = {}
    
    for month in range(1, 13):
        start_date = date(year, month, 1)
        if month == 12:
            end_date = date(year + 1, 1, 1) - date.resolution
        else:
            end_date = date(year, month + 1, 1) - date.resolution
        
        orders = get_orders_by_date_range(db, start_date, end_date)
        total_revenue = sum(order.revenue for order in orders)
        monthly_revenue[month] = float(total_revenue)
    
    return monthly_revenue 
