from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import os

from database import engine, get_db
from models import Base
from api import customers, campaigns, orders, analytics, enhanced_analytics

# Create database tables
Base.metadata.create_all(bind=engine)

# Create FastAPI app
app = FastAPI(
    title="E-Commerce Analytics API",
    description="A comprehensive e-commerce backend with customer management, marketing campaigns, and analytics",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(customers.router)
app.include_router(campaigns.router)
app.include_router(orders.router)
app.include_router(analytics.router)
app.include_router(enhanced_analytics.router)

@app.get("/")
def read_root():
    """Root endpoint with API information"""
    return {
        "message": "E-Commerce Analytics API",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": {
            "customers": "/customers",
            "campaigns": "/campaigns", 
            "orders": "/orders",
            "analytics": "/analytics"
        }
    }

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "message": "API is running"}

@app.post("/init-sample-data")
def init_sample_data(db: Session = Depends(get_db)):
    """Initialize sample data for demonstration"""
    from datetime import date, timedelta
    from decimal import Decimal
    from crud import customers as crud_customers
    from crud import campaigns as crud_campaigns
    from crud import orders as crud_orders
    from crud import products as crud_products
    from schemas import CustomerCreate, CampaignCreate, OrderCreate, ProductCreate, OrderItemCreate
    from schemas import AdSpendCreate, CustomerAcquisitionCreate
    
    try:
        # Create sample customers
        sample_customers = [
            CustomerCreate(
                customer_id="CUST001",
                signup_date=date(2023, 1, 15),
                age_group="25-34",
                gender="Female",
                region="North America",
                acquisition_channel="Facebook",
                is_repeat_customer=False
            ),
            CustomerCreate(
                customer_id="CUST002", 
                signup_date=date(2023, 2, 20),
                age_group="35-44",
                gender="Male",
                region="Europe",
                acquisition_channel="Google",
                is_repeat_customer=True
            ),
            CustomerCreate(
                customer_id="CUST003",
                signup_date=date(2023, 3, 10),
                age_group="18-24",
                gender="Female", 
                region="Asia",
                acquisition_channel="Instagram",
                is_repeat_customer=False
            )
        ]
        
        for customer in sample_customers:
            crud_customers.create_customer(db, customer)
        
        # Create sample campaigns
        sample_campaigns = [
            CampaignCreate(
                campaign_name="Summer Sale 2023",
                platform="Facebook",
                start_date=date(2023, 6, 1),
                end_date=date(2023, 8, 31),
                target_audience="Young Adults",
                creative_type="Video"
            ),
            CampaignCreate(
                campaign_name="Holiday Special",
                platform="Google",
                start_date=date(2023, 11, 1),
                end_date=date(2023, 12, 31),
                target_audience="All Ages",
                creative_type="Display"
            )
        ]
        
        for campaign in sample_campaigns:
            crud_campaigns.create_campaign(db, campaign)
        
        # Create sample products
        sample_products = [
            ProductCreate(
                product_id="PROD001",
                name="Wireless Headphones",
                category="Electronics",
                price=Decimal("99.99"),
                margin=Decimal("0.30")
            ),
            ProductCreate(
                product_id="PROD002",
                name="Running Shoes",
                category="Sports",
                price=Decimal("129.99"),
                margin=Decimal("0.40")
            ),
            ProductCreate(
                product_id="PROD003",
                name="Coffee Maker",
                category="Home",
                price=Decimal("79.99"),
                margin=Decimal("0.35")
            )
        ]
        
        for product in sample_products:
            crud_products.create_product(db, product)
        
        # Create sample orders
        sample_orders = [
            OrderCreate(
                order_id="ORD001",
                customer_id="CUST001",
                order_date=date(2023, 7, 15),
                acquisition_channel="Facebook",
                campaign_name="Summer Sale 2023",
                revenue=Decimal("99.99"),
                items=[
                    OrderItemCreate(
                        product_id="PROD001",
                        quantity=1,
                        unit_price=Decimal("99.99")
                    )
                ]
            ),
            OrderCreate(
                order_id="ORD002",
                customer_id="CUST002",
                order_date=date(2023, 12, 10),
                acquisition_channel="Google",
                campaign_name="Holiday Special",
                revenue=Decimal("209.98"),
                items=[
                    OrderItemCreate(
                        product_id="PROD002",
                        quantity=1,
                        unit_price=Decimal("129.99")
                    ),
                    OrderItemCreate(
                        product_id="PROD003",
                        quantity=1,
                        unit_price=Decimal("79.99")
                    )
                ]
            )
        ]
        
        for order in sample_orders:
            crud_orders.create_order(db, order)
        
        # Create sample ad spend
        sample_ad_spend = [
            AdSpendCreate(
                date=date(2023, 7, 1),
                platform="Facebook",
                campaign_name="Summer Sale 2023",
                spend_usd=Decimal("500.00"),
                impressions=10000,
                clicks=500,
                cpc_usd=Decimal("1.00")
            ),
            AdSpendCreate(
                date=date(2023, 12, 1),
                platform="Google",
                campaign_name="Holiday Special",
                spend_usd=Decimal("750.00"),
                impressions=15000,
                clicks=750,
                cpc_usd=Decimal("1.00")
            )
        ]
        
        for ad_spend in sample_ad_spend:
            crud_campaigns.create_ad_spend(db, ad_spend)
        
        # Create sample customer acquisition
        sample_acquisitions = [
            CustomerAcquisitionCreate(
                date=date(2023, 7, 15),
                platform="Facebook",
                campaign_name="Summer Sale 2023",
                new_customers=1,
                total_spend_usd=Decimal("500.00"),
                cac_usd=Decimal("500.00")
            ),
            CustomerAcquisitionCreate(
                date=date(2023, 12, 10),
                platform="Google",
                campaign_name="Holiday Special",
                new_customers=1,
                total_spend_usd=Decimal("750.00"),
                cac_usd=Decimal("750.00")
            )
        ]
        
        for acquisition in sample_acquisitions:
            crud_campaigns.create_customer_acquisition(db, acquisition)
        
        return {
            "message": "Sample data initialized successfully",
            "customers_created": len(sample_customers),
            "campaigns_created": len(sample_campaigns),
            "products_created": len(sample_products),
            "orders_created": len(sample_orders),
            "ad_spend_created": len(sample_ad_spend),
            "acquisitions_created": len(sample_acquisitions)
        }
        
    except Exception as e:
        return {"error": f"Failed to initialize sample data: {str(e)}"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000) 
