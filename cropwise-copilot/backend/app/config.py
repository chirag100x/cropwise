import os
from dotenv import load_dotenv

# Load environment variables from the .env file in the current or parent directories
load_dotenv()

class Settings:
    """
    Settings configuration class to hold environment variables for the backend.
    """
    # Gemini API Key for google-generativeai API integration
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
    
    # OpenWeather API Key for fetching weather data
    OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "")
    
    # Application running environment (e.g., development, production)
    ENVIRONMENT = os.getenv("ENVIRONMENT", "development")
    
    # Port on which the FastAPI backend will run
    BACKEND_PORT = int(os.getenv("BACKEND_PORT", 8000))

# Export a single settings object to be imported by other modules
settings = Settings()
