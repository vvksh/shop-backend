"""
Analytics Logic Documentation
============================

This file demonstrates how analytics are created by combining data from multiple sources.
Each function shows the data sources, calculations, and business logic used.
"""

from typing import Dict, List, Any
from datetime import date, datetime
from decimal import Decimal
from sqlalchemy.orm import Session
from sqlalchemy import func, and_, desc
from models import (
    Customer, Order, OrderItem, ProductCatalog,
    CampaignMetadata, AdSpend, CustomerAcquisition
)

class AnalyticsLogic:
    """
    Demonstrates how analytics combine data from multiple database tables
    to create meaningful business intelligence.
    """
    
    @staticmethod
    def campaign_performance_analytics(db: Session, campaign_name: str) -> Dict[str, Any]:
        """
        Campaign Performance Analytics Logic
        
        Data Sources Combined:
        1. campaign_metadata - Campaign details and metadata
        2. ad_spend - Marketing spend data
        3. customer_acquisition - Customer acquisition metrics
        4. orders - Revenue generated from campaign
        
        Business Logic:
        - ROI = (Revenue - Ad Spend) / Ad Spend
        - CAC = Ad Spend / New Customers Acquired
        - Conversion Rate = Orders / Clicks (if available)
        """
        
        # Step 1: Get campaign metadata
        campaign = db.query(CampaignMetadata).filter(
            CampaignMetadata.campaign_name == campaign_name
        ).first()
        
        if not campaign:
            return None
        
        # Step 2: Calculate total ad spend from ad_spend table
        ad_spends = db.query(AdSpend).filter(
            AdSpend.campaign_name == campaign_name
        ).all()
        
        total_spend = sum(ad_spend.spend_usd for ad_spend in ad_spends)
        total_impressions = sum(ad_spend.impressions or 0 for ad_spend in ad_spends)
        total_clicks = sum(ad_spend.clicks or 0 for ad_spend in ad_spends)
        
        # Step 3: Calculate revenue from orders table
        orders = db.query(Order).filter(
            Order.campaign_name == campaign_name
        ).all()
        
        total_revenue = sum(order.revenue for order in orders)
        total_orders_count = len(orders)
        
        # Step 4: Get customer acquisition data
        acquisitions = db.query(CustomerAcquisition).filter(
            CustomerAcquisition.campaign_name == campaign_name
        ).all()
        
        total_customers_acquired = sum(acq.new_customers for acq in acquisitions)
        
        # Step 5: Calculate business metrics
        roi = (total_revenue - total_spend) / total_spend if total_spend > 0 else 0
        cac = total_spend / total_customers_acquired if total_customers_acquired > 0 else 0
        conversion_rate = (total_orders_count / total_clicks * 100) if total_clicks > 0 else 0
        cpm = (total_spend / total_impressions * 1000) if total_impressions > 0 else 0
        
        return {
            "campaign_name": campaign_name,
            "data_sources_used": [
                "campaign_metadata",
                "ad_spend", 
                "customer_acquisition",
                "orders"
            ],
            "calculations": {
                "total_spend": float(total_spend),
                "total_revenue": float(total_revenue),
                "total_customers_acquired": total_customers_acquired,
                "total_orders": total_orders_count,
                "total_impressions": total_impressions,
                "total_clicks": total_clicks
            },
            "business_metrics": {
                "roi": float(roi),
                "cac": float(cac),
                "conversion_rate": float(conversion_rate),
                "cpm": float(cpm)
            },
            "campaign_details": {
                "platform": campaign.platform,
                "start_date": campaign.start_date,
                "end_date": campaign.end_date,
                "target_audience": campaign.target_audience
            }
        }
    
    @staticmethod
    def customer_lifetime_value_analytics(db: Session, customer_id: str) -> Dict[str, Any]:
        """
        Customer Lifetime Value Analytics Logic
        
        Data Sources Combined:
        1. customers - Customer demographics and signup info
        2. orders - Purchase history and revenue
        3. order_items - Detailed purchase items
        
        Business Logic:
        - CLV = Total Revenue + Predicted Future Value
        - Average Order Value = Total Revenue / Number of Orders
        - Purchase Frequency = Time between orders
        - Customer Tenure = Days since first order
        """
        
        # Step 1: Get customer information
        customer = db.query(Customer).filter(
            Customer.customer_id == customer_id
        ).first()
        
        if not customer:
            return None
        
        # Step 2: Get all orders for customer
        orders = db.query(Order).filter(
            Order.customer_id == customer_id
        ).order_by(Order.order_date).all()
        
        if not orders:
            return {
                "customer_id": customer_id,
                "data_sources_used": ["customers"],
                "calculations": {
                    "total_revenue": 0,
                    "total_orders": 0,
                    "avg_order_value": 0,
                    "customer_tenure_days": 0
                },
                "business_metrics": {
                    "customer_lifetime_value": 0,
                    "purchase_frequency_days": 0,
                    "repeat_customer": customer.is_repeat_customer
                }
            }
        
        # Step 3: Calculate revenue metrics
        total_revenue = sum(order.revenue for order in orders)
        total_orders_count = len(orders)
        avg_order_value = total_revenue / total_orders_count
        
        # Step 4: Calculate time-based metrics
        first_order_date = min(order.order_date for order in orders)
        last_order_date = max(order.order_date for order in orders)
        customer_tenure_days = (last_order_date - first_order_date).days
        
        # Step 5: Calculate purchase frequency
        purchase_frequency_days = customer_tenure_days / (total_orders_count - 1) if total_orders_count > 1 else 0
        
        # Step 6: Simple CLV calculation (in real world, would use predictive models)
        # For demo: CLV = Total Revenue + (Avg Order Value * Predicted Future Orders)
        predicted_future_orders = 5  # Simplified prediction
        predicted_future_value = avg_order_value * predicted_future_orders
        customer_lifetime_value = total_revenue + predicted_future_value
        
        return {
            "customer_id": customer_id,
            "data_sources_used": [
                "customers",
                "orders",
                "order_items"
            ],
            "calculations": {
                "total_revenue": float(total_revenue),
                "total_orders": total_orders_count,
                "avg_order_value": float(avg_order_value),
                "first_order_date": first_order_date,
                "last_order_date": last_order_date,
                "customer_tenure_days": customer_tenure_days
            },
            "business_metrics": {
                "customer_lifetime_value": float(customer_lifetime_value),
                "purchase_frequency_days": float(purchase_frequency_days),
                "predicted_future_value": float(predicted_future_value),
                "repeat_customer": customer.is_repeat_customer
            },
            "customer_details": {
                "region": customer.region,
                "acquisition_channel": customer.acquisition_channel,
                "age_group": customer.age_group,
                "signup_date": customer.signup_date
            }
        }
    
    @staticmethod
    def product_performance_analytics(db: Session, product_id: str) -> Dict[str, Any]:
        """
        Product Performance Analytics Logic
        
        Data Sources Combined:
        1. product_catalog - Product details and pricing
        2. order_items - Sales data and quantities
        3. orders - Order context and revenue
        
        Business Logic:
        - Total Revenue = Sum of (quantity × unit_price)
        - Units Sold = Sum of quantities
        - Average Selling Price = Total Revenue / Units Sold
        - Profit Margin = (Selling Price - Cost) / Selling Price
        """
        
        # Step 1: Get product information
        product = db.query(ProductCatalog).filter(
            ProductCatalog.product_id == product_id
        ).first()
        
        if not product:
            return None
        
        # Step 2: Get all order items for this product
        order_items = db.query(OrderItem).filter(
            OrderItem.product_id == product_id
        ).all()
        
        if not order_items:
            return {
                "product_id": product_id,
                "data_sources_used": ["product_catalog"],
                "calculations": {
                    "total_quantity_sold": 0,
                    "total_revenue": 0,
                    "avg_selling_price": 0
                },
                "business_metrics": {
                    "profit_margin": 0,
                    "total_profit": 0
                }
            }
        
        # Step 3: Calculate sales metrics
        total_quantity = sum(item.quantity or 0 for item in order_items)
        total_revenue = sum((item.quantity or 0) * (item.unit_price or 0) for item in order_items)
        avg_selling_price = total_revenue / total_quantity if total_quantity > 0 else 0
        
        # Step 4: Calculate profit metrics (assuming cost = price * (1 - margin))
        if product.price and product.margin:
            cost_per_unit = float(product.price) * (1 - float(product.margin))
            total_cost = cost_per_unit * total_quantity
            total_profit = total_revenue - total_cost
            profit_margin = (total_profit / total_revenue * 100) if total_revenue > 0 else 0
        else:
            total_profit = 0
            profit_margin = 0
        
        # Step 5: Get unique orders count
        unique_orders = len(set(item.order_id for item in order_items))
        
        return {
            "product_id": product_id,
            "data_sources_used": [
                "product_catalog",
                "order_items",
                "orders"
            ],
            "calculations": {
                "total_quantity_sold": total_quantity,
                "total_revenue": float(total_revenue),
                "avg_selling_price": float(avg_selling_price),
                "unique_orders": unique_orders
            },
            "business_metrics": {
                "profit_margin": float(profit_margin),
                "total_profit": float(total_profit),
                "revenue_per_order": float(total_revenue / unique_orders) if unique_orders > 0 else 0
            },
            "product_details": {
                "name": product.name,
                "category": product.category,
                "list_price": float(product.price) if product.price else 0,
                "margin": float(product.margin) if product.margin else 0
            }
        }
    
    @staticmethod
    def revenue_attribution_analytics(db: Session, start_date: date, end_date: date) -> Dict[str, Any]:
        """
        Revenue Attribution Analytics Logic
        
        Data Sources Combined:
        1. orders - Revenue data
        2. customers - Customer acquisition info
        3. campaigns - Campaign details
        4. attribution_log - First-touch attribution
        
        Business Logic:
        - Revenue by Acquisition Channel
        - Revenue by Campaign
        - First-touch vs Last-touch attribution
        - Customer acquisition cost vs revenue
        """
        
        # Step 1: Get orders in date range
        orders = db.query(Order).filter(
            and_(Order.order_date >= start_date, Order.order_date <= end_date)
        ).all()
        
        # Step 2: Revenue by acquisition channel
        revenue_by_channel = {}
        for order in orders:
            channel = order.acquisition_channel or "Unknown"
            if channel not in revenue_by_channel:
                revenue_by_channel[channel] = 0
            revenue_by_channel[channel] += float(order.revenue)
        
        # Step 3: Revenue by campaign
        revenue_by_campaign = {}
        for order in orders:
            campaign = order.campaign_name or "No Campaign"
            if campaign not in revenue_by_campaign:
                revenue_by_campaign[campaign] = 0
            revenue_by_campaign[campaign] += float(order.revenue)
        
        # Step 4: Get customer acquisition costs
        cac_by_channel = {}
        acquisitions = db.query(CustomerAcquisition).filter(
            and_(CustomerAcquisition.date >= start_date, CustomerAcquisition.date <= end_date)
        ).all()
        
        for acq in acquisitions:
            channel = acq.platform
            if channel not in cac_by_channel:
                cac_by_channel[channel] = {"spend": 0, "customers": 0}
            cac_by_channel[channel]["spend"] += float(acq.total_spend_usd or 0)
            cac_by_channel[channel]["customers"] += acq.new_customers
        
        # Step 5: Calculate ROI by channel
        roi_by_channel = {}
        for channel, revenue in revenue_by_channel.items():
            if channel in cac_by_channel:
                spend = cac_by_channel[channel]["spend"]
                roi = (revenue - spend) / spend if spend > 0 else 0
                roi_by_channel[channel] = float(roi)
        
        return {
            "date_range": {
                "start_date": start_date,
                "end_date": end_date
            },
            "data_sources_used": [
                "orders",
                "customers", 
                "campaigns",
                "attribution_log",
                "customer_acquisition"
            ],
            "revenue_attribution": {
                "by_acquisition_channel": revenue_by_channel,
                "by_campaign": revenue_by_campaign,
                "total_revenue": sum(revenue_by_channel.values())
            },
            "acquisition_metrics": {
                "cac_by_channel": cac_by_channel,
                "roi_by_channel": roi_by_channel
            },
            "summary": {
                "total_orders": len(orders),
                "unique_customers": len(set(order.customer_id for order in orders)),
                "avg_order_value": sum(revenue_by_channel.values()) / len(orders) if orders else 0
            }
        }

# Example usage and demonstration
def demonstrate_analytics_logic():
    """
    This function demonstrates how the analytics logic works
    and shows the data combination patterns.
    """
    
    print("🔍 Analytics Logic Demonstration")
    print("=" * 50)
    
    print("\n1. Campaign Performance Analytics:")
    print("   Data Sources: campaign_metadata + ad_spend + customer_acquisition + orders")
    print("   Key Calculation: ROI = (Revenue - Ad Spend) / Ad Spend")
    print("   Business Value: Understand which campaigns are most profitable")
    
    print("\n2. Customer Lifetime Value Analytics:")
    print("   Data Sources: customers + orders + order_items")
    print("   Key Calculation: CLV = Total Revenue + Predicted Future Value")
    print("   Business Value: Identify high-value customers for retention")
    
    print("\n3. Product Performance Analytics:")
    print("   Data Sources: product_catalog + order_items + orders")
    print("   Key Calculation: Profit Margin = (Revenue - Cost) / Revenue")
    print("   Business Value: Optimize product mix and pricing")
    
    print("\n4. Revenue Attribution Analytics:")
    print("   Data Sources: orders + customers + campaigns + attribution_log")
    print("   Key Calculation: ROI by Channel = (Revenue - CAC) / CAC")
    print("   Business Value: Optimize marketing spend allocation")
    
    print("\n📊 Data Combination Patterns:")
    print("   • Aggregation: Sum, Count, Average across related records")
    print("   • Joins: Connect related tables via foreign keys")
    print("   • Time-based: Group by date ranges for trends")
    print("   • Segmentation: Group by categories for insights")
    print("   • Attribution: Link revenue to acquisition sources")

if __name__ == "__main__":
    demonstrate_analytics_logic() 
