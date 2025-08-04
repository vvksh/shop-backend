from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import Optional
from datetime import date, datetime
from database import get_db
from crud import customers as crud_customers
from crud import campaigns as crud_campaigns
from crud import orders as crud_orders
from crud import products as crud_products

router = APIRouter(prefix="/analytics", tags=["analytics"])

@router.get("/dashboard")
def get_dashboard_data(db: Session = Depends(get_db)):
    """Get comprehensive dashboard data"""
    # Get basic counts
    total_customers = len(crud_customers.get_customers(db, limit=10000))
    total_campaigns = len(crud_campaigns.get_campaigns(db, limit=10000))
    total_orders = len(crud_orders.get_orders(db, limit=10000))
    total_products = len(crud_products.get_products(db, limit=10000))
    
    # Get revenue analytics
    revenue_analytics = crud_orders.get_revenue_analytics(db)
    
    # Get active campaigns
    active_campaigns = crud_campaigns.get_active_campaigns(db)
    
    # Get top selling products
    top_products = crud_products.get_top_selling_products(db, limit=5)
    
    return {
        "summary": {
            "total_customers": total_customers,
            "total_campaigns": total_campaigns,
            "total_orders": total_orders,
            "total_products": total_products,
            "active_campaigns": len(active_campaigns)
        },
        "revenue": revenue_analytics,
        "top_products": top_products,
        "active_campaigns": [
            {
                "campaign_name": campaign.campaign_name,
                "platform": campaign.platform,
                "start_date": campaign.start_date,
                "end_date": campaign.end_date
            }
            for campaign in active_campaigns
        ]
    }

@router.get("/campaign-performance")
def get_campaign_performance(
    start_date: Optional[date] = Query(None),
    end_date: Optional[date] = Query(None),
    db: Session = Depends(get_db)
):
    """Get campaign performance comparison"""
    campaigns = crud_campaigns.get_campaigns(db, limit=100)
    
    performance_data = []
    for campaign in campaigns:
        analytics = crud_campaigns.get_campaign_analytics(db, campaign.campaign_name)
        if analytics:
            performance_data.append(analytics)
    
    # Sort by ROI
    performance_data.sort(key=lambda x: x["roi"], reverse=True)
    
    return {
        "campaigns": performance_data,
        "total_campaigns": len(performance_data),
        "avg_roi": sum(c["roi"] for c in performance_data) / len(performance_data) if performance_data else 0,
        "avg_cac": sum(c["cac"] for c in performance_data) / len(performance_data) if performance_data else 0
    }

@router.get("/customer-segments")
def get_customer_segments(db: Session = Depends(get_db)):
    """Get customer segmentation data"""
    # Get customers by region
    regions = ["North America", "Europe", "Asia", "South America", "Africa"]
    region_data = {}
    
    for region in regions:
        customers = crud_customers.get_customers_by_region(db, region)
        region_data[region] = len(customers)
    
    # Get repeat customers
    repeat_customers = crud_customers.get_repeat_customers(db)
    
    # Get customers by acquisition channel
    channels = ["Facebook", "Google", "Instagram", "Email", "Organic"]
    channel_data = {}
    
    for channel in channels:
        customers = crud_customers.get_customers_by_acquisition_channel(db, channel)
        channel_data[channel] = len(customers)
    
    return {
        "by_region": region_data,
        "repeat_customers": len(repeat_customers),
        "by_acquisition_channel": channel_data,
        "total_customers": sum(region_data.values())
    }

@router.get("/revenue-trends")
def get_revenue_trends(
    year: int = Query(default=datetime.now().year),
    db: Session = Depends(get_db)
):
    """Get revenue trends and patterns"""
    monthly_revenue = crud_orders.get_monthly_revenue(db, year)
    
    # Calculate year-over-year growth (simplified)
    total_revenue = sum(monthly_revenue.values())
    
    return {
        "year": year,
        "monthly_breakdown": monthly_revenue,
        "total_revenue": total_revenue,
        "avg_monthly_revenue": total_revenue / 12,
        "best_month": max(monthly_revenue, key=monthly_revenue.get) if monthly_revenue else None,
        "worst_month": min(monthly_revenue, key=monthly_revenue.get) if monthly_revenue else None
    }

@router.get("/product-performance")
def get_product_performance(db: Session = Depends(get_db)):
    """Get product performance analytics"""
    top_products = crud_products.get_top_selling_products(db, limit=10)
    
    # Get products by category
    categories = ["Electronics", "Clothing", "Books", "Home", "Sports"]
    category_data = {}
    
    for category in categories:
        products = crud_products.get_products_by_category(db, category)
        category_data[category] = len(products)
    
    return {
        "top_products": top_products,
        "by_category": category_data,
        "total_products": sum(category_data.values())
    }

@router.get("/customer-lifetime-value")
def get_customer_lifetime_value(
    limit: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Get customer lifetime value analysis"""
    customers = crud_customers.get_customers(db, limit=limit)
    
    customer_lifetime_values = []
    for customer in customers:
        analytics = crud_customers.get_customer_analytics(db, customer.customer_id)
        if analytics and analytics["total_revenue"] > 0:
            customer_lifetime_values.append({
                "customer_id": customer.customer_id,
                "region": customer.region,
                "acquisition_channel": customer.acquisition_channel,
                "total_revenue": analytics["total_revenue"],
                "total_orders": analytics["total_orders"],
                "avg_order_value": analytics["avg_order_value"],
                "first_order_date": analytics["first_order_date"],
                "last_order_date": analytics["last_order_date"]
            })
    
    # Sort by total revenue
    customer_lifetime_values.sort(key=lambda x: x["total_revenue"], reverse=True)
    
    return {
        "customers": customer_lifetime_values,
        "avg_lifetime_value": sum(c["total_revenue"] for c in customer_lifetime_values) / len(customer_lifetime_values) if customer_lifetime_values else 0,
        "total_analyzed": len(customer_lifetime_values)
    } 
