from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import date
from decimal import Decimal

# Customer Schemas
class CustomerBase(BaseModel):
    signup_date: date
    age_group: Optional[str] = None
    gender: Optional[str] = None
    region: Optional[str] = None
    acquisition_channel: Optional[str] = None
    is_repeat_customer: Optional[bool] = None

class CustomerCreate(CustomerBase):
    customer_id: str

class CustomerUpdate(BaseModel):
    age_group: Optional[str] = None
    gender: Optional[str] = None
    region: Optional[str] = None
    acquisition_channel: Optional[str] = None
    is_repeat_customer: Optional[bool] = None

class Customer(CustomerBase):
    customer_id: str
    
    class Config:
        from_attributes = True

# Campaign Schemas
class CampaignBase(BaseModel):
    platform: str
    start_date: date
    end_date: date
    target_audience: Optional[str] = None
    creative_type: Optional[str] = None

class CampaignCreate(CampaignBase):
    campaign_name: str

class CampaignUpdate(BaseModel):
    platform: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    target_audience: Optional[str] = None
    creative_type: Optional[str] = None

class Campaign(CampaignBase):
    campaign_name: str
    
    class Config:
        from_attributes = True

# Ad Spend Schemas
class AdSpendBase(BaseModel):
    date: date
    platform: str
    campaign_name: str
    spend_usd: Decimal = Field(..., decimal_places=2)
    impressions: Optional[int] = None
    clicks: Optional[int] = None
    cpc_usd: Optional[Decimal] = Field(None, decimal_places=2)

class AdSpendCreate(AdSpendBase):
    pass

class AdSpend(AdSpendBase):
    id: int
    
    class Config:
        from_attributes = True

# Customer Acquisition Schemas
class CustomerAcquisitionBase(BaseModel):
    date: date
    platform: str
    campaign_name: str
    new_customers: int
    total_spend_usd: Optional[Decimal] = Field(None, decimal_places=2)
    cac_usd: Optional[Decimal] = Field(None, decimal_places=2)

class CustomerAcquisitionCreate(CustomerAcquisitionBase):
    pass

class CustomerAcquisition(CustomerAcquisitionBase):
    id: int
    
    class Config:
        from_attributes = True

# Product Schemas
class ProductBase(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    price: Optional[Decimal] = Field(None, decimal_places=2)
    margin: Optional[Decimal] = Field(None, decimal_places=2)

class ProductCreate(ProductBase):
    product_id: str

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    price: Optional[Decimal] = Field(None, decimal_places=2)
    margin: Optional[Decimal] = Field(None, decimal_places=2)

class Product(ProductBase):
    product_id: str
    
    class Config:
        from_attributes = True

# Order Item Schemas
class OrderItemBase(BaseModel):
    product_id: str
    quantity: Optional[int] = None
    unit_price: Optional[Decimal] = Field(None, decimal_places=2)

class OrderItemCreate(OrderItemBase):
    pass

class OrderItem(OrderItemBase):
    order_id: str
    
    class Config:
        from_attributes = True

# Order Schemas
class OrderBase(BaseModel):
    customer_id: str
    order_date: date
    acquisition_channel: Optional[str] = None
    campaign_name: Optional[str] = None
    revenue: Decimal = Field(..., decimal_places=2)

class OrderCreate(OrderBase):
    order_id: str
    items: Optional[List[OrderItemCreate]] = []

class OrderUpdate(BaseModel):
    acquisition_channel: Optional[str] = None
    campaign_name: Optional[str] = None
    revenue: Optional[Decimal] = Field(None, decimal_places=2)

class Order(OrderBase):
    order_id: str
    items: List[OrderItem] = []
    
    class Config:
        from_attributes = True

# Attribution Schemas
class AttributionBase(BaseModel):
    customer_id: str
    first_touch_channel: Optional[str] = None
    campaign_name: Optional[str] = None
    conversion_date: Optional[date] = None

class AttributionCreate(AttributionBase):
    pass

class AttributionUpdate(BaseModel):
    first_touch_channel: Optional[str] = None
    campaign_name: Optional[str] = None
    conversion_date: Optional[date] = None

class Attribution(AttributionBase):
    class Config:
        from_attributes = True

# Analytics Schemas
class CampaignAnalytics(BaseModel):
    campaign_name: str
    total_spend: Decimal
    total_revenue: Decimal
    roi: Decimal
    total_customers: int
    cac: Decimal

class CustomerAnalytics(BaseModel):
    customer_id: str
    total_orders: int
    total_revenue: Decimal
    avg_order_value: Decimal
    first_order_date: date
    last_order_date: date

class RevenueAnalytics(BaseModel):
    period: str
    revenue: Decimal
    orders: int
    customers: int
    avg_order_value: Decimal 
