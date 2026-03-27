from pydantic import BaseModel
from typing import Optional

class QueryRequest(BaseModel):
    """
    Pydantic model representing an incoming query request from a farmer.
    """
    query: str  # The farmer's question, required
    language: str = "auto"  # Default: "auto" — auto means detect from query
    lat: Optional[float] = None  # Optional farmer's latitude
    lon: Optional[float] = None  # Optional farmer's longitude

class WeatherRequest(BaseModel):
    """
    Pydantic model representing a weather data request.
    """
    lat: float  # Required latitude
    lon: float  # Required longitude

class SchemeRequest(BaseModel):
    """
    Pydantic model representing a request for government agricultural schemes.
    """
    crop_type: Optional[str] = None  # Optional crop type
    state: Optional[str] = None  # Optional state
