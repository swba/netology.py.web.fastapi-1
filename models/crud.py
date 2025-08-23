from sqlmodel import Session, SQLModel


def save(obj: SQLModel, session: Session):
    """A general function to save a model instance."""
    session.add(obj)
    session.commit()
    session.refresh(obj)


def delete(obj: SQLModel, session: Session):
    """A general function to delete a model instance."""
    session.delete(obj)
    session.commit()
