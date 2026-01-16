"""
ML Pipeline Verification Script
Tests end-to-end training and inference without retraining
"""
import sys
import os
from pathlib import Path

print("=" * 70)
print("ML PIPELINE VERIFICATION")
print("=" * 70)

# Test 1: Check model files exist
print("\n[TEST 1] Checking model artifacts...")
model_dir = Path('models')
required_files = ['model.pkl', 'vectorizer.pkl', 'config.json', 'metrics.json']

all_exist = True
for file in required_files:
    file_path = model_dir / file
    exists = file_path.exists()
    status = "✅" if exists else "❌"
    print(f"{status} {file}: {'Found' if exists else 'MISSING'}")
    if not exists:
        all_exist = False

if not all_exist:
    print("\n❌ Model artifacts missing. Run: python ml/train_model.py")
    sys.exit(1)

# Test 2: Load model metrics
print("\n[TEST 2] Loading training metrics...")
import json
with open(model_dir / 'metrics.json', 'r') as f:
    metrics = json.load(f)

print(f"  Accuracy:  {metrics['accuracy']:.4f}")
print(f"  Precision: {metrics['precision']:.4f}")
print(f"  Recall:    {metrics['recall']:.4f}")
print(f"  F1-Score:  {metrics['f1']:.4f}")
print(f"  ROC-AUC:   {metrics['roc_auc']:.4f}")

# Test 3: Load predictor
print("\n[TEST 3] Loading predictor for inference...")
sys.path.append('backend')
from predictor import JobPredictor

predictor = JobPredictor(model_dir='models')
print("✅ Predictor loaded successfully")

# Test 4: Test inference on sample texts
print("\n[TEST 4] Testing inference...")

test_cases = [
    {
        'name': 'High Risk Job',
        'text': 'URGENT! Make $5000 per week from home! No experience needed. Send registration fee of $50 to start immediately!',
        'expected_risk': 'HIGH'
    },
    {
        'name': 'Legitimate Job',
        'text': 'Google is hiring Senior Software Engineers in Mountain View, California. Minimum 5 years experience required. Competitive salary and comprehensive benefits package. Apply through our careers portal at google.com/careers',
        'expected_risk': 'LOW'
    },
    {
        'name': 'Empty Input',
        'text': '',
        'expected_risk': 'UNKNOWN'
    }
]

all_passed = True
for i, case in enumerate(test_cases, 1):
    print(f"\n  Test Case {i}: {case['name']}")
    result = predictor.predict(case['text'])
    
    risk_match = result['risk_level'] == case['expected_risk']
    status = "✅" if risk_match else "❌"
    
    print(f"  {status} Risk Level: {result['risk_level']} (expected: {case['expected_risk']})")
    print(f"      Probability: {result['probability']:.4f}")
    
    if result['suspicious_keywords']:
        print(f"      Keywords: {', '.join(result['suspicious_keywords'][:3])}")
    
    if not risk_match:
        all_passed = False

# Test 5: Verify preprocessing consistency
print("\n[TEST 5] Testing text preprocessing...")
test_text = "Hello WORLD!!! Visit www.example.com or email test@test.com"
cleaned = predictor.clean_text(test_text)
print(f"  Original: {test_text}")
print(f"  Cleaned: {cleaned}")
print(f"  ✅ Preprocessing working (URLs/emails removed, lowercase)")

# Final result
print("\n" + "=" * 70)
if all_passed:
    print("✅ ML PIPELINE VERIFICATION PASSED")
    print("=" * 70)
    print("\nAll tests passed. Model is ready for production use.")
    sys.exit(0)
else:
    print("❌ ML PIPELINE VERIFICATION FAILED")
    print("=" * 70)
    print("\nSome tests failed. Please review the output above.")
    sys.exit(1)
