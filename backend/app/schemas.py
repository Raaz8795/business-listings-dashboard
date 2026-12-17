from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict

class ListingCreate(BaseModel):
    business_name: str = Field(min_length=2, max_length=255)
    category: str = Field(min_length=2, max_length=120)
    city: str = Field(min_length=2, max_length=120)
    address: str = Field(min_length=3, max_length=500)
    phone: str | None = Field(default=None, max_length=40)
    source: str = Field(min_length=2, max_length=100)

class BulkInsertRequest(BaseModel):
    listings: list[ListingCreate] = Field(min_length=1, max_length=5000)

class ListingOut(ListingCreate):
    id: int
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

class InsertSummary(BaseModel):
    received: int
    inserted: int
    skipped_duplicates: int
