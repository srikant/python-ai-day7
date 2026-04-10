import pytest_asyncio
from app.database import connect_to_mongo, close_mongo_connection, get_database


@pytest_asyncio.fixture(scope="function", autouse=True)
async def mongo_container():
    await connect_to_mongo()
    db = get_database()
    await db.sentiments.delete_many({})
    yield
    await db.sentiments.delete_many({})
    await close_mongo_connection()
