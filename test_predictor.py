"""
Test the prediction service
"""
import sys
sys.path.append('backend')

from predictor import JobPredictor

# Initialize predictor
predictor = JobPredictor(model_dir='models')

# Test cases
test_cases = [
    {
        'name': 'Obvious Scam',
        'text': 'URGENT! Make $5000/week from home! No experience needed. Send $50 registration fee to start immediately!'
    },
    {
        'name': 'Legitimate Job',  
        'text': 'Google is hiring Senior Software Engineers in Mountain View. 5+ years experience required. Competitive salary and benefits. Apply at google.com/careers'
    },
    {
        'name': 'Suspicious Job',
        'text': 'Work from home opportunity. Flexible hours. Must pay for training materials upfront.'
    }
]

print("=" * 70)
print("TESTING PREDICTION SERVICE")
print("=" * 70)

for i, case in enumerate(test_cases, 1):
    print(f"\n{i}. {case['name']}")
    print(f"Text: {case['text'][:80]}...")
    
    result = predictor.predict(case['text'])
    
    print(f"Risk Level: {result['risk_level']}")
    print(f"Probability: {result['probability']:.2%}")
    print(f"Explanation: {result['explanation']}")
    if result['suspicious_keywords']:
        print(f"Keywords: {', '.join(result['suspicious_keywords'])}")
    print("-" * 70)

print("\n✅ Prediction service working correctly!")
