"""
Backend API Verification
Tests FastAPI endpoints
"""
import requests
import json
import time

API_BASE = "http://localhost:8000"

print("=" * 70)
print("BACKEND API VERIFICATION")
print("=" * 70)

# Test 1: Health Check
print("\n[TEST 1] Health check endpoint...")
try:
    response = requests.get(f"{API_BASE}/health", timeout=5)
    if response.status_code == 200:
        data = response.json()
        print(f"  Status: {response.status_code}")
        print(f"  Model loaded: {data.get('model_loaded')}")
        print("  PASSED")
    else:
        print(f"  FAILED: Status {response.status_code}")
except Exception as e:
    print(f"  FAILED: {e}")
    print("\n  Make sure backend is running:")
    print("  cd backend && uvicorn main:app --reload")
    exit(1)

# Test 2: Analyze endpoint - High risk
print("\n[TEST 2] Analyze endpoint - High risk job...")
payload = {
    "text": "URGENT! Make $5000 per week from home! No experience needed. Send $50 registration fee!"
}
response = requests.post(f"{API_BASE}/analyze", json=payload)
data = response.json()

print(f"  Status: {response.status_code}")
print(f"  Probability: {data['probability']}")
print(f"  Risk Level: {data['risk_level']}")
print(f"  Keywords: {data['suspicious_keywords']}")
print(f"  Expected: HIGH risk")
print(f"  PASSED" if data['risk_level'] == 'HIGH' else f"  FAILED")

# Test 3: Analyze endpoint - Low risk
print("\n[TEST 3] Analyze endpoint - Legitimate job...")
payload = {
    "text": "Google is hiring Senior Software Engineers. 5+ years experience required. Competitive salary and benefits. Apply at google.com/careers"
}
response = requests.post(f"{API_BASE}/analyze", json=payload)
data = response.json()

print(f"  Status: {response.status_code}")
print(f"  Probability: {data['probability']}")
print(f"  Risk Level: {data['risk_level']}")
print(f"  Expected: LOW risk")
print(f"  PASSED" if data['risk_level'] == 'LOW' else f"  FAILED")

# Test 4: Empty input handling
print("\n[TEST 4] Error handling - Empty input...")
payload = {"text": ""}
response = requests.post(f"{API_BASE}/analyze", json=payload)
data = response.json()

print(f"  Status: {response.status_code}")
print(f"  Risk Level: {data['risk_level']}")
print(f"  Expected: UNKNOWN")
print(f"  PASSED" if data['risk_level'] == 'UNKNOWN' else f"  FAILED")

# Test 5: Malformed input handling
print("\n[TEST 5] Error handling - Too short input...")
payload = {"text": "abc"}
response = requests.post(f"{API_BASE}/analyze", json=payload)
print(f"  Status: {response.status_code}")
print(f"  Response received: {'PASSED' if response.status_code in [200, 422] else 'FAILED'}")

print("\n" + "=" * 70)
print("BACKEND API VERIFICATION COMPLETE")
print("=" * 70)
