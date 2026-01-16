# FastAPI Backend

## Installation

```bash
pip install -r requirements.txt
```

## Running the Server

```bash
# Development mode with auto-reload
uvicorn main:app --reload --port 8000

# Production mode
uvicorn main:app --host 0.0.0.0 --port 8000
```

## API Endpoints

### POST /analyze
Analyze a job posting for fraud indicators.

**Request:**
```json
{
  "text": "Your complete job posting text here..."
}
```

**Response:**
```json
{
  "probability": 0.85,
  "risk_level": "HIGH",
  "suspicious_keywords": ["urgent", "payment", "guarantee"],
  "explanation": "This job posting has strong indicators of being fraudulent..."
}
```

### GET /health
Check API health status.

## Docker Deployment

```bash
# Build image
docker build -t fake-job-api .

# Run container
docker run -p 8000:8000 fake-job-api
```

## API Documentation

Once running, visit:
- Interactive docs: http://localhost:8000/
- Alternative docs: http://localhost:8000/redoc
