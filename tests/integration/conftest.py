import pytest
import pytest_asyncio
from app.database import connect_to_mongo, close_mongo_connection, get_database

@pytest.fixture(scope="module")
async def mongo_container():
    await connect_to_mongo()
    yield
    await close_mongo_connection()