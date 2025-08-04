from sqlalchemy.orm import Session
from sqlalchemy import func, and_
from models import CampaignMetadata, AdSpend, CustomerAcquisition, Order
from schemas import CampaignCreate, CampaignUpdate, AdSpendCreate, CustomerAcquisitionCreate
from typing import List, Optional
from datetime import date
from decimal import Decimal

# Campaign Metadata CRUD
def create_campaign(db: Session, campaign: CampaignCreate) -> CampaignMetadata:
    db_campaign = CampaignMetadata(**campaign.dict())
    db.add(db_campaign)
    db.commit()
    db.refresh(db_campaign)
    return db_campaign

def get_campaign(db: Session, campaign_name: str) -> Optional[CampaignMetadata]:
    return db.query(CampaignMetadata).filter(CampaignMetadata.campaign_name == campaign_name).first()

def get_campaigns(db: Session, skip: int = 0, limit: int = 100) -> List[CampaignMetadata]:
    return db.query(CampaignMetadata).offset(skip).limit(limit).all()

def update_campaign(db: Session, campaign_name: str, campaign: CampaignUpdate) -> Optional[CampaignMetadata]:
    db_campaign = get_campaign(db, campaign_name)
    if db_campaign:
        update_data = campaign.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_campaign, field, value)
        db.commit()
        db.refresh(db_campaign)
    return db_campaign

def delete_campaign(db: Session, campaign_name: str) -> bool:
    db_campaign = get_campaign(db, campaign_name)
    if db_campaign:
        db.delete(db_campaign)
        db.commit()
        return True
    return False

# Ad Spend CRUD
def create_ad_spend(db: Session, ad_spend: AdSpendCreate) -> AdSpend:
    db_ad_spend = AdSpend(**ad_spend.dict())
    db.add(db_ad_spend)
    db.commit()
    db.refresh(db_ad_spend)
    return db_ad_spend

def get_ad_spend_by_campaign(db: Session, campaign_name: str) -> List[AdSpend]:
    return db.query(AdSpend).filter(AdSpend.campaign_name == campaign_name).all()

def get_ad_spend_by_date_range(db: Session, start_date: date, end_date: date) -> List[AdSpend]:
    return db.query(AdSpend).filter(
        and_(AdSpend.date >= start_date, AdSpend.date <= end_date)
    ).all()

# Customer Acquisition CRUD
def create_customer_acquisition(db: Session, acquisition: CustomerAcquisitionCreate) -> CustomerAcquisition:
    db_acquisition = CustomerAcquisition(**acquisition.dict())
    db.add(db_acquisition)
    db.commit()
    db.refresh(db_acquisition)
    return db_acquisition

def get_customer_acquisition_by_campaign(db: Session, campaign_name: str) -> List[CustomerAcquisition]:
    return db.query(CustomerAcquisition).filter(
        CustomerAcquisition.campaign_name == campaign_name
    ).all()

# Campaign Analytics
def get_campaign_analytics(db: Session, campaign_name: str):
    """Get comprehensive campaign analytics including ROI and CAC"""
    campaign = get_campaign(db, campaign_name)
    if not campaign:
        return None
    
    # Get total ad spend
    ad_spends = get_ad_spend_by_campaign(db, campaign_name)
    total_spend = sum(ad_spend.spend_usd for ad_spend in ad_spends)
    
    # Get total revenue from orders
    orders = db.query(Order).filter(Order.campaign_name == campaign_name).all()
    total_revenue = sum(order.revenue for order in orders)
    
    # Get customer acquisition data
    acquisitions = get_customer_acquisition_by_campaign(db, campaign_name)
    total_customers = sum(acq.new_customers for acq in acquisitions)
    
    # Calculate metrics
    roi = (total_revenue - total_spend) / total_spend if total_spend > 0 else 0
    cac = total_spend / total_customers if total_customers > 0 else 0
    
    return {
        "campaign_name": campaign_name,
        "total_spend": float(total_spend),
        "total_revenue": float(total_revenue),
        "roi": float(roi),
        "total_customers": total_customers,
        "cac": float(cac),
        "platform": campaign.platform,
        "start_date": campaign.start_date,
        "end_date": campaign.end_date
    }

def get_campaigns_by_platform(db: Session, platform: str) -> List[CampaignMetadata]:
    return db.query(CampaignMetadata).filter(CampaignMetadata.platform == platform).all()

def get_active_campaigns(db: Session, current_date: date = None) -> List[CampaignMetadata]:
    if current_date is None:
        current_date = date.today()
    
    return db.query(CampaignMetadata).filter(
        and_(
            CampaignMetadata.start_date <= current_date,
            CampaignMetadata.end_date >= current_date
        )
    ).all() 
