from datetime import datetime, date
from decimal import Decimal

from sqlmodel import SQLModel, Field


class AdvertisementBase(SQLModel):
    title: str = Field(index=True, max_length=100)
    description: str
    price: Decimal = Field(max_digits=12, decimal_places=2)


class Advertisement(AdvertisementBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    created: datetime = Field(default_factory=datetime.now)


class AdvertisementCreate(AdvertisementBase):
    pass


class AdvertisementUpdate(AdvertisementBase):
    title: str | None = Field(max_length=100, default=None)
    description: str | None = None
    price: Decimal | None = Field(max_digits=12, decimal_places=2, default=None)


class AdvertisementSearch(SQLModel):
    title: str | None = None
    description: str | None = None
    price: Decimal | None = None
    price_ge: Decimal | None = None
    price_le: Decimal | None = None
    created_date: date | None = None
