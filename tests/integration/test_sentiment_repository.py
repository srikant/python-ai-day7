import pytest
import pytest_asyncio
from app.repository import SentimentRepository
from app.models import SentimentResult
from app.database import get_database


@pytest.mark.asyncio
async def test_save_and_retrieve_sentiment(mongo_container):
    repo = SentimentRepository()
    result = SentimentResult(
        text="Hello",
        sentiment="positive",
        score=0.95,
        timestamp="2025-01-15T10:00:00Z",
    )
    await repo.save(result)
    retrieved = await repo.find_by_text("Hello")
    assert retrieved is not None
    assert retrieved.sentiment == "positive"
    assert retrieved.score == 0.95
    assert retrieved.text == "Hello"
    db = get_database()
    await db.sentiments.delete_one({"text": "Hello"})
