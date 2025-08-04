from sqlalchemy import Column, String, Date, Boolean, Numeric, Integer, ForeignKey, Text
from sqlalchemy.orm import relationship
from database import Base
from datetime import date

class Customer(Base):
    __tablename__ = "customers"
    
    customer_id = Column(String, primary_key=True, index=True)
    signup_date = Column(Date, nullable=False)
    age_group = Column(String)
    gender = Column(String)
    region = Column(String)
    acquisition_channel = Column(String)
    is_repeat_customer = Column(Boolean)
    
    # Relationships
    orders = relationship("Order", back_populates="customer")
    attribution = relationship("AttributionLog", back_populates="customer", uselist=False)

class CampaignMetadata(Base):
    __tablename__ = "campaign_metadata"
    
    campaign_name = Column(String, primary_key=True, index=True)
    platform = Column(String, nullable=False)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    target_audience = Column(String)
    creative_type = Column(String)
    
    # Relationships
    ad_spends = relationship("AdSpend", back_populates="campaign")
    customer_acquisitions = relationship("CustomerAcquisition", back_populates="campaign")
    orders = relationship("Order", back_populates="campaign")
    attributions = relationship("AttributionLog", back_populates="campaign")

class AdSpend(Base):
    __tablename__ = "ad_spend"
    
    id = Column(Integer, primary_key=True, index=True)
    date = Column(Date, nullable=False)
    platform = Column(String, nullable=False)
    campaign_name = Column(String, ForeignKey("campaign_metadata.campaign_name"), nullable=False)
    spend_usd = Column(Numeric(10, 2), nullable=False)
    impressions = Column(Integer)
    clicks = Column(Integer)
    cpc_usd = Column(Numeric(10, 2))
    
    # Relationships
    campaign = relationship("CampaignMetadata", back_populates="ad_spends")

class CustomerAcquisition(Base):
    __tablename__ = "customer_acquisition"
    
    id = Column(Integer, primary_key=True, index=True)
    date = Column(Date, nullable=False)
    platform = Column(String, nullable=False)
    campaign_name = Column(String, ForeignKey("campaign_metadata.campaign_name"), nullable=False)
    new_customers = Column(Integer, nullable=False)
    total_spend_usd = Column(Numeric(10, 2))
    cac_usd = Column(Numeric(10, 2))
    
    # Relationships
    campaign = relationship("CampaignMetadata", back_populates="customer_acquisitions")

class Order(Base):
    __tablename__ = "orders"
    
    order_id = Column(String, primary_key=True, index=True)
    customer_id = Column(String, ForeignKey("customers.customer_id"), nullable=False)
    order_date = Column(Date, nullable=False)
    acquisition_channel = Column(String)
    campaign_name = Column(String, ForeignKey("campaign_metadata.campaign_name"))
    revenue = Column(Numeric(10, 2), nullable=False)
    
    # Relationships
    customer = relationship("Customer", back_populates="orders")
    campaign = relationship("CampaignMetadata", back_populates="orders")
    order_items = relationship("OrderItem", back_populates="order")

class AttributionLog(Base):
    __tablename__ = "attribution_log"
    
    customer_id = Column(String, ForeignKey("customers.customer_id"), primary_key=True)
    first_touch_channel = Column(String)
    campaign_name = Column(String, ForeignKey("campaign_metadata.campaign_name"))
    conversion_date = Column(Date)
    
    # Relationships
    customer = relationship("Customer", back_populates="attribution")
    campaign = relationship("CampaignMetadata", back_populates="attributions")

class ProductCatalog(Base):
    __tablename__ = "product_catalog"
    
    product_id = Column(String, primary_key=True, index=True)
    name = Column(String)
    category = Column(String)
    price = Column(Numeric(10, 2))
    margin = Column(Numeric(5, 2))
    
    # Relationships
    order_items = relationship("OrderItem", back_populates="product")

class OrderItem(Base):
    __tablename__ = "order_items"
    
    order_id = Column(String, ForeignKey("orders.order_id"), primary_key=True)
    product_id = Column(String, ForeignKey("product_catalog.product_id"), primary_key=True)
    quantity = Column(Integer)
    unit_price = Column(Numeric(10, 2))
    
    # Relationships
    order = relationship("Order", back_populates="order_items")
    product = relationship("ProductCatalog", back_populates="order_items") 
