import pytest
import pytest_asyncio
from fastapi.testclient import TestClient
from app.main import app
from app.database import connect_to_mongo, close_mongo_connection

@pytest_asyncio.fixture(scope="module", autouse=True)
async def setup_mongo():
    await connect_to_mongo()
    yield
    await close_mongo_connection()

@pytest.fixture(scope="function")
def test_app_with_mongo(setup_mongo):
    with TestClient(app) as client:
        yield client