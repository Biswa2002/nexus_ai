from google import genai
from google.genai import types

from app.config import settings
from app.schemas.ticket_schema import TicketAnalysis


class TicketAnalysisService:

    def __init__(self):
        self.client = genai.Client(
            api_key=settings.GEMINI_API_KEY
        )

    def analyze_ticket(self, message: str) -> TicketAnalysis:

        response = self.client.models.generate_content(
            model=settings.GEMINI_MODEL,
            contents=f"""
            Analyze the following customer support message.

            Customer message:
            {message}

            Identify:
            1. Issue category
            2. Priority
            3. Customer sentiment
            4. Short summary
            """,
            config=types.GenerateContentConfig(
                system_instruction=(
                    "You are a professional customer support analyst. "
                    "Classify customer messages accurately. "
                    "Never invent information."
                ),
                response_mime_type="application/json",
                response_schema=TicketAnalysis,
                temperature=0.1
            )
        )

        if response.parsed is None:
            raise ValueError("Gemini could not generate valid ticket analysis")

        return response.parsed

