from sqlalchemy import Column, Integer, String, DateTime, UniqueConstraint, func
from .database import Base

class Listing(Base):
    __tablename__ = "listing_master"
    __table_args__ = (UniqueConstraint("business_name", "city", "address", name="uq_listing_identity"),)

    id = Column(Integer, primary_key=True, index=True)
    business_name = Column(String(255), nullable=False, index=True)
    category = Column(String(120), nullable=False, index=True)
    city = Column(String(120), nullable=False, index=True)
    address = Column(String(500), nullable=False)
    phone = Column(String(40), nullable=True)
    source = Column(String(100), nullable=False, index=True)
    created_at = Column(DateTime, server_default=func.current_timestamp(), nullable=False)
