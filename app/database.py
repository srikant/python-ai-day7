import os
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase

class Database:
    client: AsyncIOMotorClient = None
    db: AsyncIOMotorDatabase = None

db = Database()

async def connect_to_mongo():
    mongo_url = os.getenv("MONGO_URL", "mongodb://localhost:27017")
    db_name = os.getenv("MONGO_DB", "sentiment_db")
    db.client = AsyncIOMotorClient(mongo_url)
    db.db = db.client[db_name]

async def close_mongo_connection():
    db.client.close()

def get_database() -> AsyncIOMotorDatabase:
    return db.db