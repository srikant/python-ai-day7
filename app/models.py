from pydantic import BaseModel
from datetime import datetime

class SentimentResult(BaseModel):
    text: str
    sentiment: str
    score: float
    timestamp: str
