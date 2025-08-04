from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from typing import Optional, Dict, Any
from datetime import date, datetime
from database import get_db
from analytics_logic import AnalyticsLogic

router = APIRouter(prefix="/enhanced-analytics", tags=["enhanced-analytics"])

@router.get("/campaign-performance/{campaign_name}")
def get_detailed_campaign_analytics(campaign_name: str, db: Session = Depends(get_db)):
    """
    Get detailed campaign performance analytics showing data sources and calculations.
    
    This endpoint demonstrates how campaign analytics combine data from:
    - campaign_metadata (campaign details)
    - ad_spend (marketing costs)
    - customer_acquisition (customer data)
    - orders (revenue data)
    """
    analytics = AnalyticsLogic.campaign_performance_analytics(db, campaign_name)
    if not analytics:
        raise HTTPException(status_code=404, detail="Campaign not found")
    return analytics

@router.get("/customer-lifetime-value/{customer_id}")
def get_detailed_customer_analytics(customer_id: str, db: Session = Depends(get_db)):
    """
    Get detailed customer lifetime value analytics showing data sources and calculations.
    
    This endpoint demonstrates how customer analytics combine data from:
    - customers (demographics, signup info)
    - orders (purchase history)
    - order_items (detailed purchases)
    """
    analytics = AnalyticsLogic.customer_lifetime_value_analytics(db, customer_id)
    if not analytics:
        raise HTTPException(status_code=404, detail="Customer not found")
    return analytics

@router.get("/product-performance/{product_id}")
def get_detailed_product_analytics(product_id: str, db: Session = Depends(get_db)):
    """
    Get detailed product performance analytics showing data sources and calculations.
    
    This endpoint demonstrates how product analytics combine data from:
    - product_catalog (product details, pricing)
    - order_items (sales data)
    - orders (order context)
    """
    analytics = AnalyticsLogic.product_performance_analytics(db, product_id)
    if not analytics:
        raise HTTPException(status_code=404, detail="Product not found")
    return analytics

@router.get("/revenue-attribution")
def get_revenue_attribution_analytics(
    start_date: date = Query(...),
    end_date: date = Query(...),
    db: Session = Depends(get_db)
):
    """
    Get revenue attribution analytics showing data sources and calculations.
    
    This endpoint demonstrates how attribution analytics combine data from:
    - orders (revenue data)
    - customers (acquisition info)
    - campaigns (campaign details)
    - customer_acquisition (acquisition costs)
    """
    analytics = AnalyticsLogic.revenue_attribution_analytics(db, start_date, end_date)
    return analytics

@router.get("/data-flow-diagram")
def get_analytics_data_flow():
    """
    Returns a visual representation of how analytics data flows through the system.
    """
    return {
        "title": "E-Commerce Analytics Data Flow",
        "description": "How analytics combine data from multiple database tables",
        "data_flow": {
            "campaign_performance": {
                "description": "Campaign ROI and effectiveness analysis",
                "data_sources": [
                    {
                        "table": "campaign_metadata",
                        "purpose": "Campaign details, platform, dates, target audience"
                    },
                    {
                        "table": "ad_spend", 
                        "purpose": "Marketing spend, impressions, clicks, CPC"
                    },
                    {
                        "table": "customer_acquisition",
                        "purpose": "New customers acquired, CAC metrics"
                    },
                    {
                        "table": "orders",
                        "purpose": "Revenue generated from campaign"
                    }
                ],
                "calculations": [
                    "ROI = (Revenue - Ad Spend) / Ad Spend",
                    "CAC = Ad Spend / New Customers",
                    "Conversion Rate = Orders / Clicks",
                    "CPM = (Ad Spend / Impressions) * 1000"
                ],
                "business_value": "Optimize marketing spend and campaign effectiveness"
            },
            "customer_lifetime_value": {
                "description": "Customer value and retention analysis",
                "data_sources": [
                    {
                        "table": "customers",
                        "purpose": "Demographics, signup date, acquisition channel"
                    },
                    {
                        "table": "orders",
                        "purpose": "Purchase history, order dates, revenue"
                    },
                    {
                        "table": "order_items",
                        "purpose": "Detailed purchase items and quantities"
                    }
                ],
                "calculations": [
                    "CLV = Total Revenue + Predicted Future Value",
                    "Average Order Value = Total Revenue / Number of Orders",
                    "Purchase Frequency = Time between orders",
                    "Customer Tenure = Days since first order"
                ],
                "business_value": "Identify high-value customers for retention strategies"
            },
            "product_performance": {
                "description": "Product sales and profitability analysis",
                "data_sources": [
                    {
                        "table": "product_catalog",
                        "purpose": "Product details, pricing, margins"
                    },
                    {
                        "table": "order_items",
                        "purpose": "Sales quantities and unit prices"
                    },
                    {
                        "table": "orders",
                        "purpose": "Order context and revenue attribution"
                    }
                ],
                "calculations": [
                    "Total Revenue = Sum of (quantity × unit_price)",
                    "Profit Margin = (Revenue - Cost) / Revenue",
                    "Units Sold = Sum of quantities",
                    "Average Selling Price = Total Revenue / Units Sold"
                ],
                "business_value": "Optimize product mix, pricing, and inventory"
            },
            "revenue_attribution": {
                "description": "Revenue attribution to marketing channels",
                "data_sources": [
                    {
                        "table": "orders",
                        "purpose": "Revenue data with acquisition channel"
                    },
                    {
                        "table": "customers",
                        "purpose": "Customer acquisition information"
                    },
                    {
                        "table": "campaigns",
                        "purpose": "Campaign details and performance"
                    },
                    {
                        "table": "customer_acquisition",
                        "purpose": "Acquisition costs by channel"
                    }
                ],
                "calculations": [
                    "Revenue by Channel = Sum revenue by acquisition_channel",
                    "ROI by Channel = (Revenue - CAC) / CAC",
                    "Revenue by Campaign = Sum revenue by campaign_name",
                    "Average Order Value = Total Revenue / Number of Orders"
                ],
                "business_value": "Optimize marketing spend allocation across channels"
            }
        },
        "data_combination_patterns": {
            "aggregation": "Sum, Count, Average across related records",
            "joins": "Connect related tables via foreign keys",
            "time_based": "Group by date ranges for trends",
            "segmentation": "Group by categories for insights",
            "attribution": "Link revenue to acquisition sources"
        }
    }

@router.get("/analytics-comparison")
def compare_analytics_methods():
    """
    Compare different approaches to building analytics.
    """
    return {
        "title": "Analytics Implementation Comparison",
        "methods": {
            "simple_aggregation": {
                "description": "Basic counts and sums from single tables",
                "example": "Total customers, total orders, total revenue",
                "complexity": "Low",
                "business_value": "Basic reporting and KPIs"
            },
            "cross_table_analytics": {
                "description": "Combine data from multiple related tables",
                "example": "Customer lifetime value, campaign ROI",
                "complexity": "Medium", 
                "business_value": "Strategic insights and optimization"
            },
            "attribution_analytics": {
                "description": "Link outcomes to multiple input sources",
                "example": "Revenue attribution to marketing channels",
                "complexity": "High",
                "business_value": "Marketing optimization and budget allocation"
            },
            "predictive_analytics": {
                "description": "Use historical data to predict future outcomes",
                "example": "Customer churn prediction, demand forecasting",
                "complexity": "Very High",
                "business_value": "Proactive decision making and planning"
            }
        },
        "implementation_approach": {
            "current_implementation": "Cross-table analytics with basic attribution",
            "next_steps": [
                "Add more sophisticated attribution models",
                "Implement predictive analytics",
                "Add real-time analytics capabilities",
                "Create automated reporting dashboards"
            ]
        }
    } 
