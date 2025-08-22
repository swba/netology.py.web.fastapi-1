from sqlmodel import SQLModel, create_engine

import config


engine = create_engine(config.DB_URL)

def drop_tables() -> None:
    SQLModel.metadata.drop_all(engine)

def create_tables():
    SQLModel.metadata.create_all(engine)

def dispose_engine():
    engine.dispose()
