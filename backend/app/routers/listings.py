from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import select, or_
from ..database import get_db
from ..models import Listing
from ..schemas import ListingCreate, BulkInsertRequest, ListingOut, InsertSummary

router = APIRouter(prefix="/api/listings", tags=["Listings"])

@router.post("/bulk", response_model=InsertSummary)
def bulk_insert(payload: BulkInsertRequest, db: Session = Depends(get_db)):
    inserted = 0
    skipped = 0
    for item in payload.listings:
        values = item.model_dump()
        exists = db.scalar(select(Listing.id).where(
            Listing.business_name == values["business_name"],
            Listing.city == values["city"],
            Listing.address == values["address"]
        ))
        if exists:
            skipped += 1
            continue
        db.add(Listing(**values))
        inserted += 1
    db.commit()
    return {"received": len(payload.listings), "inserted": inserted, "skipped_duplicates": skipped}

@router.get("", response_model=list[ListingOut])
def get_listings(
    search: str | None = Query(default=None, max_length=120),
    city: str | None = None,
    category: str | None = None,
    source: str | None = None,
    limit: int = Query(default=100, ge=1, le=500),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db)
):
    stmt = select(Listing)
    if search:
        term = f"%{search}%"
        stmt = stmt.where(or_(Listing.business_name.like(term), Listing.address.like(term)))
    if city: stmt = stmt.where(Listing.city == city)
    if category: stmt = stmt.where(Listing.category == category)
    if source: stmt = stmt.where(Listing.source == source)
    return list(db.scalars(stmt.order_by(Listing.business_name).offset(offset).limit(limit)).all())
