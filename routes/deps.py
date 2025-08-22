from typing import Annotated

from fastapi import Depends
from sqlmodel import Session

from models import engine


def _get_session():
    with Session(engine) as session:
        yield session

SessionDep = Annotated[Session, Depends(_get_session)]
