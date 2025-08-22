import pytest

from models import drop_tables


@pytest.fixture(scope="session", autouse=True)
def init_database():
    drop_tables()
    yield
