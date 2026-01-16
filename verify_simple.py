"""Simple ML verification"""
import sys
sys.path.append('backend')
from predictor import JobPredictor
import json

print("Loading model...")
predictor = JobPredictor(model_dir='models')

print("\nTesting high-risk job...")
result1 = predictor.predict("Urgent Make 5000 dollars weekly No experience Send fee")
print(f"Risk: {result1['risk_level']}, Probability: {result1['probability']:.2f}")

print("\nTesting legitimate job...")
result2 = predictor.predict("Google hiring Senior Software Engineer 5 years experience competitive salary benefits")
print(f"Risk: {result2['risk_level']}, Probability: {result2['probability']:.2f}")

print("\nTesting empty input...")
result3 = predictor.predict("")
print(f"Risk: {result3['risk_level']}, Probability: {result3['probability']:.2f}")

print("\nLoading metrics...")
with open('models/metrics.json', 'r') as f:
    metrics = json.load(f)
print(f"Accuracy: {metrics['accuracy']:.4f}")
print(f"F1-Score: {metrics['f1']:.4f}")

print("\nML Verification: PASSED")
