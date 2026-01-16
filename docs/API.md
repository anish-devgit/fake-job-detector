# API Documentation

## Base URL
```
http://localhost:8000
```

## Endpoints

### 1. Health Check

**GET** `/health`

Check if the API is running and the model is loaded.

**Response**
```json
{
  "status": "healthy",
  "message": "API is running and model is loaded",
  "model_loaded": true
}
```

**Status Codes**
- `200 OK` - API is healthy
- `500 Internal Server Error` - API or model error

---

### 2. Analyze Job Posting

**POST** `/analyze`

Analyze a job posting for fraud indicators.

**Request Body**
```json
{
  "text": "Senior Software Engineer at TechCorp. Looking for experienced developers..."
}
```

**Parameters**
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| text | string | Yes | Combined job posting text (min 10 characters) |

**Response**
```json
{
  "probability": 0.15,
  "risk_level": "LOW",
  "suspicious_keywords": [],
  "explanation": "This job posting appears legitimate based on our analysis."
}
```

**Response Fields**
| Field | Type | Description |
|-------|------|-------------|
| probability | float | Fraud probability (0.0 to 1.0) |
| risk_level | string | Risk classification: LOW, MEDIUM, or HIGH |
| suspicious_keywords | array | List of suspicious terms found |
| explanation | string | Human-readable analysis explanation |

**Status Codes**
- `200 OK` - Analysis successful
- `422 Unprocessable Entity` - Invalid request body
- `500 Internal Server Error` - Analysis failed

**Example - High Risk Job**

Request:
```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "text": "URGENT! Make $5000/week from home! No experience needed. Send $50 registration fee to start immediately. Guaranteed income!"
  }'
```

Response:
```json
{
  "probability": 0.92,
  "risk_level": "HIGH",
  "suspicious_keywords": [
    "urgent",
    "registration fee",
    "guaranteed income",
    "immediately",
    "easy money"
  ],
  "explanation": "This job posting has strong indicators of being fraudulent. We recommend extreme caution."
}
```

**Example - Legitimate Job**

Request:
```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Google is hiring Senior Software Engineers for our Cloud Platform team. 5+ years experience required. Competitive salary and benefits. Apply through our careers portal."
  }'
```

Response:
```json
{
  "probability": 0.08,
  "risk_level": "LOW",
  "suspicious_keywords": [],
  "explanation": "This job posting appears legitimate based on our analysis."
}
```

---

## Risk Level Classification

| Risk Level | Probability Range | Recommendation |
|-----------|-------------------|----------------|
| **LOW** | < 0.3 | Job appears legitimate, safe to proceed |
| **MEDIUM** | 0.3 - 0.7 | Some suspicious characteristics, exercise caution |
| **HIGH** | ≥ 0.7 | Strong fraud indicators, extreme caution advised |

---

## Error Responses

**Invalid Request**
```json
{
  "detail": [
    {
      "loc": ["body", "text"],
      "msg": "field required",
      "type": "value_error.missing"
    }
  ]
}
```

**Internal Server Error**
```json
{
  "error": "Internal server error",
  "message": "Model prediction failed: <error details>"
}
```

---

## Rate Limiting

Currently, there are **no rate limits** on the local API. In production, consider implementing rate limiting for API protection.

---

## CORS

The API has CORS enabled for all origins (`*`) to support Chrome extension access. In production, restrict to specific origins:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["chrome-extension://YOUR_EXTENSION_ID"],
    ...
)
```

---

## Interactive Documentation

Once the API is running, visit:

- **Swagger UI**: http://localhost:8000/
- **ReDoc**: http://localhost:8000/redoc

These provide interactive API documentation where you can test endpoints directly.

---

## Python Client Example

```python
import requests

# API endpoint
API_URL = "http://localhost:8000/analyze"

# Job posting text
job_text = """
Senior Product Manager at StartupCo
We're looking for an experienced PM to lead our product strategy.
Requirements: 5+ years in product management, MBA preferred.
Competitive salary, equity, and benefits.
"""

# Make request
response = requests.post(
    API_URL,
    json={"text": job_text}
)

# Parse response
result = response.json()

print(f"Risk Level: {result['risk_level']}")
print(f"Probability: {result['probability']:.2%}")
print(f"Explanation: {result['explanation']}")

if result['suspicious_keywords']:
    print(f"Suspicious Keywords: {', '.join(result['suspicious_keywords'])}")
```

---

## JavaScript Client Example

```javascript
// API endpoint
const API_URL = 'http://localhost:8000/analyze';

// Job posting text
const jobText = `
Senior Software Engineer at TechCorp
Looking for experienced developers to join our team...
`;

// Make request
fetch(API_URL, {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({ text: jobText })
})
  .then(response => response.json())
  .then(result => {
    console.log('Risk Level:', result.risk_level);
    console.log('Probability:', (result.probability * 100).toFixed(1) + '%');
    console.log('Explanation:', result.explanation);
    
    if (result.suspicious_keywords.length > 0) {
      console.log('Suspicious Keywords:', result.suspicious_keywords);
    }
  })
  .catch(error => {
    console.error('Analysis failed:', error);
  });
```

---

## Support

For API-related issues:
- Check [GitHub Issues](https://github.com/yourusername/fake-job-detector/issues)
- Review [CONTRIBUTING.md](../CONTRIBUTING.md)
- Ask in [Discussions](https://github.com/yourusername/fake-job-detector/discussions)
