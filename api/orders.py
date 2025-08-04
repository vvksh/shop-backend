from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date
from database import get_db
from crud import orders as crud_orders
from schemas import Order, OrderCreate, OrderUpdate

router = APIRouter(prefix="/orders", tags=["orders"])

@router.post("/", response_model=Order)
def create_order(order: OrderCreate, db: Session = Depends(get_db)):
    """Create a new order with optional order items"""
    db_order = crud_orders.get_order(db, order_id=order.order_id)
    if db_order:
        raise HTTPException(status_code=400, detail="Order already exists")
    return crud_orders.create_order(db=db, order=order)

@router.get("/", response_model=List[Order])
def read_orders(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Get list of orders with pagination"""
    orders = crud_orders.get_orders(db, skip=skip, limit=limit)
    return orders

@router.get("/{order_id}", response_model=Order)
def read_order(order_id: str, db: Session = Depends(get_db)):
    """Get a specific order by ID"""
    db_order = crud_orders.get_order(db, order_id=order_id)
    if db_order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return db_order

@router.put("/{order_id}", response_model=Order)
def update_order(
    order_id: str, 
    order: OrderUpdate, 
    db: Session = Depends(get_db)
):
    """Update an order"""
    db_order = crud_orders.update_order(db, order_id=order_id, order=order)
    if db_order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return db_order

@router.delete("/{order_id}")
def delete_order(order_id: str, db: Session = Depends(get_db)):
    """Delete an order"""
    success = crud_orders.delete_order(db, order_id=order_id)
    if not success:
        raise HTTPException(status_code=404, detail="Order not found")
    return {"message": "Order deleted successfully"}

@router.get("/customer/{customer_id}", response_model=List[Order])
def get_orders_by_customer(customer_id: str, db: Session = Depends(get_db)):
    """Get all orders for a specific customer"""
    orders = crud_orders.get_orders_by_customer(db, customer_id=customer_id)
    return orders

@router.get("/campaign/{campaign_name}", response_model=List[Order])
def get_orders_by_campaign(campaign_name: str, db: Session = Depends(get_db)):
    """Get all orders for a specific campaign"""
    orders = crud_orders.get_orders_by_campaign(db, campaign_name=campaign_name)
    return orders

@router.get("/date-range/")
def get_orders_by_date_range(
    start_date: date = Query(...),
    end_date: date = Query(...),
    db: Session = Depends(get_db)
):
    """Get orders within a date range"""
    orders = crud_orders.get_orders_by_date_range(db, start_date=start_date, end_date=end_date)
    return orders

@router.get("/analytics/revenue")
def get_revenue_analytics(
    start_date: Optional[date] = Query(None),
    end_date: Optional[date] = Query(None),
    db: Session = Depends(get_db)
):
    """Get revenue analytics for a date range"""
    analytics = crud_orders.get_revenue_analytics(db, start_date=start_date, end_date=end_date)
    return analytics

@router.get("/analytics/monthly/{year}")
def get_monthly_revenue(year: int, db: Session = Depends(get_db)):
    """Get monthly revenue breakdown for a year"""
    monthly_revenue = crud_orders.get_monthly_revenue(db, year=year)
    return monthly_revenue 
