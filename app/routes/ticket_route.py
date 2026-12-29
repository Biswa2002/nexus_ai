from fastapi import APIRouter, HTTPException
from httpx2 import request

from app.schemas.chat_schema import TicketRequest
from app.schemas.ticket_schema import TicketAnalysis
from app.services.ticket_service import TicketAnalysisService

router = APIRouter()


@router.post("/analyze-ticket", response_model=TicketAnalysis)
def analyze_ticket(request: TicketRequest):
    try:
        ticket_analysis_service = TicketAnalysisService()
        return ticket_analysis_service.analyze_ticket(request.message)

    except ValueError as error:
        raise HTTPException(
            status_code=502,
            detail=str(error)
        )