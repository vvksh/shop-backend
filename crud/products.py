from sqlalchemy.orm import Session
from sqlalchemy import func
from models import ProductCatalog, OrderItem
from schemas import ProductCreate, ProductUpdate
from typing import List, Optional
from decimal import Decimal

def create_product(db: Session, product: ProductCreate) -> ProductCatalog:
    db_product = ProductCatalog(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

def get_product(db: Session, product_id: str) -> Optional[ProductCatalog]:
    return db.query(ProductCatalog).filter(ProductCatalog.product_id == product_id).first()

def get_products(db: Session, skip: int = 0, limit: int = 100) -> List[ProductCatalog]:
    return db.query(ProductCatalog).offset(skip).limit(limit).all()

def get_products_by_category(db: Session, category: str) -> List[ProductCatalog]:
    return db.query(ProductCatalog).filter(ProductCatalog.category == category).all()

def update_product(db: Session, product_id: str, product: ProductUpdate) -> Optional[ProductCatalog]:
    db_product = get_product(db, product_id)
    if db_product:
        update_data = product.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_product, field, value)
        db.commit()
        db.refresh(db_product)
    return db_product

def delete_product(db: Session, product_id: str) -> bool:
    db_product = get_product(db, product_id)
    if db_product:
        db.delete(db_product)
        db.commit()
        return True
    return False

def get_product_sales_analytics(db: Session, product_id: str):
    """Get sales analytics for a specific product"""
    product = get_product(db, product_id)
    if not product:
        return None
    
    # Get all order items for this product
    order_items = db.query(OrderItem).filter(OrderItem.product_id == product_id).all()
    
    if not order_items:
        return {
            "product_id": product_id,
            "product_name": product.name,
            "total_quantity_sold": 0,
            "total_revenue": 0,
            "avg_unit_price": 0,
            "total_orders": 0
        }
    
    total_quantity = sum(item.quantity or 0 for item in order_items)
    total_revenue = sum((item.quantity or 0) * (item.unit_price or 0) for item in order_items)
    total_orders = len(set(item.order_id for item in order_items))
    avg_unit_price = total_revenue / total_quantity if total_quantity > 0 else 0
    
    return {
        "product_id": product_id,
        "product_name": product.name,
        "total_quantity_sold": total_quantity,
        "total_revenue": float(total_revenue),
        "avg_unit_price": float(avg_unit_price),
        "total_orders": total_orders
    }

def get_top_selling_products(db: Session, limit: int = 10):
    """Get top selling products by revenue"""
    # Get product sales grouped by product
    product_sales = db.query(
        ProductCatalog.product_id,
        ProductCatalog.name,
        ProductCatalog.category,
        func.sum(OrderItem.quantity).label('total_quantity'),
        func.sum(OrderItem.quantity * OrderItem.unit_price).label('total_revenue')
    ).join(OrderItem, ProductCatalog.product_id == OrderItem.product_id)\
     .group_by(ProductCatalog.product_id, ProductCatalog.name, ProductCatalog.category)\
     .order_by(func.sum(OrderItem.quantity * OrderItem.unit_price).desc())\
     .limit(limit).all()
    
    return [
        {
            "product_id": sale.product_id,
            "name": sale.name,
            "category": sale.category,
            "total_quantity": sale.total_quantity or 0,
            "total_revenue": float(sale.total_revenue or 0)
        }
        for sale in product_sales
    ]

def get_products_by_price_range(db: Session, min_price: Decimal, max_price: Decimal) -> List[ProductCatalog]:
    return db.query(ProductCatalog).filter(
        ProductCatalog.price >= min_price,
        ProductCatalog.price <= max_price
    ).all() 
