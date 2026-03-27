from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import query
from app.models.response_models import HealthResponse
from app.config import settings

# 1. Create FastAPI app with title "CropWise API", version "1.0.0"
app = FastAPI(title="CropWise API", version="1.0.0")

# 2. Add CORSMiddleware with requested settings
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "https://*.vercel.app"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 3. Include the query router with prefix "/api/v1"
app.include_router(query.router, prefix="/api/v1")

@app.on_event("startup")
async def startup_event():
    """
    Triggered when the server launches successfully.
    """
    try:
        print(f"🌾 CropWise API is running on port {settings.BACKEND_PORT}")
    except Exception as e:
        print(f"Failed to run startup event: {e}")

# 4. Add GET /health endpoint returning HealthResponse
@app.get("/health", response_model=HealthResponse)
async def health_check():
    """
    Returns the server health and basic environmental context.
    """
    try:
        return HealthResponse(
            status="ok",
            version="1.0.0",
            environment=settings.ENVIRONMENT
        )
    except Exception as e:
        return HealthResponse(
            status=f"error: {str(e)}",
            version="1.0.0",
            environment=settings.ENVIRONMENT
        )

# 5. Add a root GET / endpoint returning a simple message
@app.get("/")
async def root():
    """
    Root endpoint for general verification.
    """
    try:
        return {"message": "CropWise API is running"}
    except Exception as e:
        return {"message": f"Error: {str(e)}"}
