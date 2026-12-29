from typing import Literal
from pydantic import BaseModel


class TicketAnalysis(BaseModel):
    category: str
    priority: Literal["low", "medium", "high"]
    sentiment: Literal["positive", "neutral", "negative"]
    summary: str