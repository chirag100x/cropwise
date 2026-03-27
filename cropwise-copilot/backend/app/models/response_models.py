from pydantic import BaseModel
from typing import List, Dict, Any

class QueryResponse(BaseModel):
    """
    Pydantic model representing the response struct sent back for a farmer's query.
    """
    answer: str  # The AI-generated answer
    language_detected: str  # What language was detected
    sources: List[str]  # List of document sources used
    weather_context: Dict[str, Any]  # Weather data used 
    schemes: List[Dict[str, Any]]  # Matching schemes

class HealthResponse(BaseModel):
    """
    Pydantic model representing the health check response of the server.
    """
    status: str  # Status indicator (e.g., "ok")
    version: str  # Deployed API version
    environment: str  # Server environment 
