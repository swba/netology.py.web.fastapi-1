from contextlib import asynccontextmanager

from fastapi import FastAPI

from models import create_tables, dispose_engine
from routes import advertisements


# noinspection PyUnusedLocal
@asynccontextmanager
async def lifespan(app: FastAPI):
    create_tables()
    yield
    dispose_engine()

app = FastAPI(
    title="Advertisements API",
    description="CRUD operations on advertisements.",
    lifespan=lifespan
)
app.include_router(advertisements.router)
