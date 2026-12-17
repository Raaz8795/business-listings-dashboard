from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import select, func
from ..database import get_db
from ..models import Listing

router = APIRouter(prefix="/api/dashboard", tags=["Dashboard"])

def grouped_count(db: Session, field):
    rows = db.execute(select(field.label("name"), func.count(Listing.id).label("count"))
                      .group_by(field).order_by(func.count(Listing.id).desc())).all()
    return [{"name": row.name, "count": row.count} for row in rows]

@router.get("/summary")
def summary(db: Session = Depends(get_db)):
    return {
        "total_businesses": db.scalar(select(func.count(Listing.id))) or 0,
        "cities": db.scalar(select(func.count(func.distinct(Listing.city)))) or 0,
        "categories": db.scalar(select(func.count(func.distinct(Listing.category)))) or 0,
        "sources": db.scalar(select(func.count(func.distinct(Listing.source)))) or 0,
    }

@router.get("/city-wise")
def city_wise(db: Session = Depends(get_db)):
    return grouped_count(db, Listing.city)

@router.get("/category-wise")
def category_wise(db: Session = Depends(get_db)):
    return grouped_count(db, Listing.category)

@router.get("/source-wise")
def source_wise(db: Session = Depends(get_db)):
    return grouped_count(db, Listing.source)
