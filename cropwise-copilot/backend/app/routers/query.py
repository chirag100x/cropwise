from fastapi import APIRouter, HTTPException
from app.models.request_models import QueryRequest
from app.models.response_models import QueryResponse
from app.services import gemini_service

# Create a FastAPI Router for our search/query endpoints
router = APIRouter()

@router.post("/query", response_model=QueryResponse)
async def handle_query(request: QueryRequest):
    """
    POST /query endpoint
    Receives farmer questions and returns an AI-powered answer along with relevant context.
    """
    try:
        # Call the Gemini service; RAG context is empty for now
        answer = gemini_service.generate_answer(query=request.query, context="")
        
        # Build and return the successful response payload
        return QueryResponse(
            answer=answer,
            language_detected="auto",
            sources=[],
            weather_context={},
            schemes=[]
        )
    except Exception as e:
        # If an error happens processing the internal response or endpoint wiring
        print(f"Exception handling query mapping: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
