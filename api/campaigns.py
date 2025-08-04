from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date
from database import get_db
from crud import campaigns as crud_campaigns
from schemas import (
    Campaign, CampaignCreate, CampaignUpdate,
    AdSpend, AdSpendCreate,
    CustomerAcquisition, CustomerAcquisitionCreate
)

router = APIRouter(prefix="/campaigns", tags=["campaigns"])

# Campaign Metadata Routes
@router.post("/", response_model=Campaign)
def create_campaign(campaign: CampaignCreate, db: Session = Depends(get_db)):
    """Create a new campaign"""
    db_campaign = crud_campaigns.get_campaign(db, campaign_name=campaign.campaign_name)
    if db_campaign:
        raise HTTPException(status_code=400, detail="Campaign already exists")
    return crud_campaigns.create_campaign(db=db, campaign=campaign)

@router.get("/", response_model=List[Campaign])
def read_campaigns(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Get list of campaigns with pagination"""
    campaigns = crud_campaigns.get_campaigns(db, skip=skip, limit=limit)
    return campaigns

@router.get("/{campaign_name}", response_model=Campaign)
def read_campaign(campaign_name: str, db: Session = Depends(get_db)):
    """Get a specific campaign by name"""
    db_campaign = crud_campaigns.get_campaign(db, campaign_name=campaign_name)
    if db_campaign is None:
        raise HTTPException(status_code=404, detail="Campaign not found")
    return db_campaign

@router.put("/{campaign_name}", response_model=Campaign)
def update_campaign(
    campaign_name: str, 
    campaign: CampaignUpdate, 
    db: Session = Depends(get_db)
):
    """Update a campaign"""
    db_campaign = crud_campaigns.update_campaign(db, campaign_name=campaign_name, campaign=campaign)
    if db_campaign is None:
        raise HTTPException(status_code=404, detail="Campaign not found")
    return db_campaign

@router.delete("/{campaign_name}")
def delete_campaign(campaign_name: str, db: Session = Depends(get_db)):
    """Delete a campaign"""
    success = crud_campaigns.delete_campaign(db, campaign_name=campaign_name)
    if not success:
        raise HTTPException(status_code=404, detail="Campaign not found")
    return {"message": "Campaign deleted successfully"}

@router.get("/{campaign_name}/analytics")
def get_campaign_analytics(campaign_name: str, db: Session = Depends(get_db)):
    """Get comprehensive campaign analytics including ROI and CAC"""
    analytics = crud_campaigns.get_campaign_analytics(db, campaign_name=campaign_name)
    if analytics is None:
        raise HTTPException(status_code=404, detail="Campaign not found")
    return analytics

@router.get("/platform/{platform}", response_model=List[Campaign])
def get_campaigns_by_platform(platform: str, db: Session = Depends(get_db)):
    """Get campaigns by platform"""
    campaigns = crud_campaigns.get_campaigns_by_platform(db, platform=platform)
    return campaigns

@router.get("/active/", response_model=List[Campaign])
def get_active_campaigns(
    current_date: Optional[date] = Query(None),
    db: Session = Depends(get_db)
):
    """Get currently active campaigns"""
    campaigns = crud_campaigns.get_active_campaigns(db, current_date=current_date)
    return campaigns

# Ad Spend Routes
@router.post("/{campaign_name}/ad-spend", response_model=AdSpend)
def create_ad_spend(
    campaign_name: str,
    ad_spend: AdSpendCreate,
    db: Session = Depends(get_db)
):
    """Add ad spend data for a campaign"""
    # Verify campaign exists
    campaign = crud_campaigns.get_campaign(db, campaign_name=campaign_name)
    if not campaign:
        raise HTTPException(status_code=404, detail="Campaign not found")
    
    # Override campaign_name to ensure consistency
    ad_spend_data = ad_spend.dict()
    ad_spend_data["campaign_name"] = campaign_name
    
    return crud_campaigns.create_ad_spend(db=db, ad_spend=AdSpendCreate(**ad_spend_data))

@router.get("/{campaign_name}/ad-spend", response_model=List[AdSpend])
def get_campaign_ad_spend(campaign_name: str, db: Session = Depends(get_db)):
    """Get all ad spend data for a campaign"""
    ad_spends = crud_campaigns.get_ad_spend_by_campaign(db, campaign_name=campaign_name)
    return ad_spends

# Customer Acquisition Routes
@router.post("/{campaign_name}/acquisition", response_model=CustomerAcquisition)
def create_customer_acquisition(
    campaign_name: str,
    acquisition: CustomerAcquisitionCreate,
    db: Session = Depends(get_db)
):
    """Add customer acquisition data for a campaign"""
    # Verify campaign exists
    campaign = crud_campaigns.get_campaign(db, campaign_name=campaign_name)
    if not campaign:
        raise HTTPException(status_code=404, detail="Campaign not found")
    
    # Override campaign_name to ensure consistency
    acquisition_data = acquisition.dict()
    acquisition_data["campaign_name"] = campaign_name
    
    return crud_campaigns.create_customer_acquisition(db=db, acquisition=CustomerAcquisitionCreate(**acquisition_data))

@router.get("/{campaign_name}/acquisition", response_model=List[CustomerAcquisition])
def get_campaign_acquisition(campaign_name: str, db: Session = Depends(get_db)):
    """Get all customer acquisition data for a campaign"""
    acquisitions = crud_campaigns.get_customer_acquisition_by_campaign(db, campaign_name=campaign_name)
    return acquisitions 
