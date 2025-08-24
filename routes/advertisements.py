from typing import Annotated

from fastapi import APIRouter, Path, HTTPException, Depends, status
from sqlmodel import select, col, cast, DATE

from models import crud
from models.advertisement import (
    Advertisement,
    AdvertisementCreate,
    AdvertisementUpdate,
    AdvertisementSearch
)

from .deps import SessionDep


def _load_advertisement(
        id: Annotated[int, Path(gt=0, title="Advertisement ID")],
        session: SessionDep
) -> Advertisement:
    advertisement: Advertisement | None = session.get(Advertisement, id)
    if advertisement is None:
        raise HTTPException(404, f"Advertisement with id={id} not found")
    return advertisement

AdvertisementDep = Annotated[Advertisement, Depends(_load_advertisement)]


router = APIRouter(prefix='/api/v1/advertisements', tags=['advertisements'])


@router.post('/', status_code=status.HTTP_201_CREATED)
async def advertisements_post(
        data: AdvertisementCreate,
        session: SessionDep
) -> Advertisement:
    advertisement = Advertisement.model_validate(data)
    crud.save(advertisement, session)
    return advertisement

@router.get('/')
async def advertisements_search(
        search: Annotated[AdvertisementSearch, Depends()],
        session: SessionDep
) -> list[Advertisement]:
    stmt = select(Advertisement).order_by(col(Advertisement.created).desc())
    if search.title:
        stmt = stmt.where(col(Advertisement.title).ilike(f'%{search.title}%'))
    if search.description:
        stmt = stmt.where(col(Advertisement.description).ilike(f'%{search.description}%'))
    if search.price:
        stmt = stmt.where(Advertisement.price == search.price)
    if search.price_ge:
        stmt = stmt.where(Advertisement.price >= search.price_ge)
    if search.price_le:
        stmt = stmt.where(Advertisement.price <= search.price_le)
    if search.created_date:
        stmt = stmt.where(cast(Advertisement.created, DATE) == search.created_date)
    return session.scalars(stmt)

@router.get('/{id}')
async def advertisements_get(advertisement: AdvertisementDep) -> Advertisement:
    return advertisement

@router.patch('/{id}')
async def advertisements_patch(
        advertisement: AdvertisementDep,
        data: AdvertisementUpdate,
        session: SessionDep
) -> Advertisement:
    data = data.model_dump(exclude_unset=True)
    advertisement.sqlmodel_update(data)
    crud.save(advertisement, session)
    return advertisement

@router.delete('/{id}')
async def advertisements_delete(
        advertisement: AdvertisementDep,
        session: SessionDep
) -> dict:
    crud.delete(advertisement, session)
    return {
        'message': "Advertisement deleted successfully"
    }
