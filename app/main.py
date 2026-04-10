from fastapi import FastAPI
from app.models import SentimentResult
from app.repository import SentimentRepository
from app.database import connect_to_mongo, close_mongo_connection
from contextlib import asynccontextmanager
from bson import ObjectId
import json

@asynccontextmanager
async def lifespan(app: FastAPI):
    await connect_to_mongo()

    yield

    await close_mongo_connection()

app = FastAPI(lifespan=lifespan)
repo = SentimentRepository()

@app.post("/")
async def root():
    return {"message":"Sentiment API"}

@app.post("/analyze")
async def analyze_sentiment(payload:dict):
    from app.database import get_database
    db = get_database()
    text = payload.get("text","")

    if "hello" in text.lower() or "hi" in text.lower():
        sentiment = "positive"
        score = 0.9
    else:
        sentiment = "negative"
        score = 0.1
    
    from datetime import datetime
    result = SentimentResult(text=text, sentiment=sentiment, score=score, timestamp=datetime.utcnow().isoformat())
    await repo.save(result)
    
    doc = await db.sentiments.find_one({"text":text})
    return {
        "id":str(doc["_id"]),
        "sentiment":sentiment,
        "score":score,
        "timestamp":result.timestamp
    }

@app.get("/history")
async def get_history():
    from app.database import get_database
    db = get_database()
    cursor = db.sentiments.find()
    results = []
    async for doc in cursor:
        results.append({
            "id":str(doc["_id"]),
            "text":doc["text"],
            "sentiment":doc["sentiment"],
            "score":doc["score"],
            "timestamp":doc["timestamp"]
        })

    return results

@app.delete("/history/{item_id}", status_code=204)
async def delete_history_item(item_id:str):
    from app.database import get_database
    db = get_database()
    await db.sentiments.delete_one({"_id":ObjectId(item_id)})    

    from fastapi import Response
    return Response(status_code=204)

@app.get("/sentiment/{text}")
async def get_sentiment(text:str):
    result = await repo.find_by_text(text)
    if result:
        return result
    else:
        return {"error":"Not found"}