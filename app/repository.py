from typing import Union
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.models import SentimentResult
from app.database import get_database

class SentimentRepository:
    def __init__(self):
        pass

    async def save(self, result: SentimentResult) -> None:
        db = get_database()
        doc = result.model_dump()
        await db.sentiments.insert_one(doc)

    async def find_by_text(self, text:str) -> Union[SentimentResult, None]:
        db = get_database()
        doc = await db.sentiments.find_one({"text": text})
        if doc:
            return SentimentResult(**doc)
        else:
            return None