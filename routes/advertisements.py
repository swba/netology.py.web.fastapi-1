from typing import Annotated

from fastapi import APIRouter, Path, HTTPException, Depends, status

from models.advertisement import (
    Advertisement,
    AdvertisementCreate,
    AdvertisementUpdate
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
async def advertisements_post(data: AdvertisementCreate, session: SessionDep):
    advertisement = Advertisement.model_validate(data)
    session.add(advertisement)
    session.commit()
    session.refresh(advertisement)
    return advertisement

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
    session.add(advertisement)
    session.commit()
    session.refresh(advertisement)
    return advertisement

@router.delete('/{id}')
async def advertisements_delete(
        advertisement: AdvertisementDep,
        session: SessionDep
) -> dict:
    session.delete(advertisement)
    session.commit()
    return {
        'message': "Advertisement deleted successfully"
    }
