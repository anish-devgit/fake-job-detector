"""
Fake Job Detection API - FastAPI Backend
Provides endpoints for analyzing job postings for fraud indicators
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
from predictor import get_predictor
from models import JobPostingRequest, AnalysisResponse, HealthResponse

# Create FastAPI app
app = FastAPI(
    title="Fake Job Detection API",
    description="AI-powered API for detecting fraudulent job postings using explainable NLP",
    version="1.0.0",
    docs_url="/",
    redoc_url="/redoc"
)

# Add CORS middleware for Chrome extension
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your Chrome extension ID
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load predictor on startup
@app.on_event("startup")
async def startup_event():
    """Initialize predictor on startup"""
    try:
        get_predictor()
        print("🚀 API started successfully")
    except Exception as e:
        print(f"❌ Error loading model: {e}")
        raise

@app.get("/health", response_model=HealthResponse, tags=["Health"])
async def health_check():
    """
    Health check endpoint
    
    Returns the API status and model loading state
    """
    try:
        predictor = get_predictor()
        return HealthResponse(
            status="healthy",
            message="API is running and model is loaded",
            model_loaded=True
        )
    except Exception as e:
        return HealthResponse(
            status="unhealthy",
            message=f"Model loading error: {str(e)}",
            model_loaded=False
        )

@app.post("/analyze", response_model=AnalysisResponse, tags=["Analysis"])
async def analyze_job_posting(request: JobPostingRequest):
    """
    Analyze a job posting for fraud indicators
    
    **Request Body:**
    - `text`: Combined job posting text (title, description, requirements, etc.)
    
    **Response:**
    - `probability`: Fraud probability (0-1)
    - `risk_level`: LOW, MEDIUM, or HIGH
    - `suspicious_keywords`: Top suspicious terms found
    - `explanation`: Human-readable analysis
    
    **Example Request:**
    ```json
    {
        "text": "Urgent! Make $5000/week from home. No experience needed. Send $50 registration fee."
    }
    ```
    
    **Example Response:**
    ```json
    {
        "probability": 0.92,
        "risk_level": "HIGH",
        "suspicious_keywords": ["urgent", "registration fee", "guaranteed income"],
        "explanation": "This job posting has strong indicators of being fraudulent..."
    }
    ```
    """
    try:
        # Get predictor
        predictor = get_predictor()
        
        # Make prediction
        result = predictor.predict(request.text)
        
        return AnalysisResponse(**result)
    
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error analyzing job posting: {str(e)}"
        )

@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """Global exception handler"""
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error",
            "message": str(exc)
        }
    )

if __name__ == "__main__":
    # Run server
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
