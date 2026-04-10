import pytest
import pytest_asyncio
from app.database import connect_to_mongo, close_mongo_connection, get_database

@pytest_asyncio.fixture(scope="module")
async def mongo_container():
    await connect_to_mongo()
    yield
    await close_mongo_connection()

@pytest.mark.asyncio
async def test_insert_and_find_document(mongo_container):
    db = get_database()
    collection = db["test_collection"]
    test_doc = {"name": "integration test", "value": 42}
    result = await collection.insert_one(test_doc)
    
    assert result.inserted_id is not None

    found = await collection.find_one({"name": "integration test"})
    assert found is not None
    assert found["value"] == 42

    await collection.delete_one({"name": "integration test"})