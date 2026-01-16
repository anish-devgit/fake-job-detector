"""
Fake Job Detection - Prediction Service

WHY this module exists:
- Separates ML prediction logic from API routing (single responsibility)
- Provides a clean interface for loading models and making predictions
- Implements explainability through keyword extraction
- Ensures consistent text preprocessing between training and inference

This service is the bridge between raw user input and actionable fraud detection.
"""

import os
import pickle
import numpy as np
import json
from pathlib import Path
import re
from typing import List, Tuple, Optional
import nltk
from nltk.corpus import stopwords

class JobPredictor:
    """
    Service for predicting fake jobs and extracting suspicious keywords.
    
    WHY separate class:
    - Encapsulates all prediction logic in one place
    - Allows for easy testing and mocking
    - Singleton pattern ensures model is loaded only once (performance)
    """
    
    def __init__(self, model_dir: Optional[str] = None):
        """
        Load trained model and vectorizer
        
        WHY configurable model_dir:
        - Supports different deployment environments (local, Docker, cloud)
        - No hardcoded paths = easier testing and deployment
        - Falls back to environment variable, then default
        
        Args:
            model_dir: Path to model directory (optional, uses env var or default)
        """
        # WHY this logic: Flexible configuration for different environments
        # Priority: function argument > environment variable > default relative path
        if model_dir is None:
            model_dir = os.getenv('MODEL_DIR', '../models')
        
        model_path = Path(model_dir)
        
        # WHY separate try-except: Clear error messages for debugging
        try:
            # Load model
            with open(model_path / 'model.pkl', 'rb') as f:
                self.model = pickle.load(f)
            
            # Load vectorizer (must match training exactly)
            with open(model_path / 'vectorizer.pkl', 'rb') as f:
                self.vectorizer = pickle.load(f)
            
            # Load config for reference
            with open(model_path / 'config.json', 'r') as f:
                self.config = json.load(f)
        
        except FileNotFoundError as e:
            raise FileNotFoundError(
                f"Model files not found in {model_path}. "
                "Please run 'python ml/train_model.py' first."
            ) from e
        
        # WHY lazy download: Only download if needed, graceful handling
        try:
            self.stop_words = set(stopwords.words('english'))
        except LookupError:
            nltk.download('stopwords', quiet=True)
            self.stop_words = set(stopwords.words('english'))
        
        print(f"✅ Model loaded successfully from {model_path}")
    
    def clean_text(self, text: str) -> str:
        """
        Clean and normalize text (MUST match training preprocessing exactly)
        
        WHY each step:
        - Lowercase: Reduces vocabulary size, "Job" == "job"
        - Remove URLs/emails: They don't indicate fake jobs, just noise
        - Remove special chars: Focus on semantic content
        - Remove stopwords: "the", "a", "an" don't help classification
        - Min length 3: Single letters/typos filtered out
        
        This MUST be identical to ml/train_model.py preprocessing or predictions fail!
        """
        if not text:
            return ""
        
        # Convert to lowercase (WHY: case-insensitive matching)
        text = str(text).lower()
        
        # Remove URLs (WHY: legitimate jobs also have URLs, not discriminative)
        text = re.sub(r'http\S+|www\.\S+', '', text)
        
        # Remove email addresses (WHY: same reason as URLs)
        text = re.sub(r'\S+@\S+', '', text)
        
        # Remove special characters and digits (WHY: focus on words, not formatting)
        text = re.sub(r'[^a-zA-Z\s]', ' ', text)
        
        # Remove extra whitespace (WHY: normalize spacing)
        text = re.sub(r'\s+', ' ', text).strip()
        
        # Remove stopwords (WHY: "the", "is", "a" don't indicate fraud)
        tokens = text.split()
        tokens = [word for word in tokens if word not in self.stop_words and len(word) > 2]
        
        return ' '.join(tokens)
    
    def extract_suspicious_keywords(self, text: str, top_n: int = 5) -> List[Tuple[str, float]]:
        """
        Extract top suspicious keywords from the text
        
        WHY this approach:
        - TF-IDF score: How important is this word in THIS document?
        - Model coefficient: How much does this word indicate fraud?
        - Multiply them: Find words that are both present AND fraud-indicating
        - This is explainable AI: users see EXACTLY why job was flagged
        
        Returns:
            List of (keyword, suspicion_score) tuples
        """
        cleaned = self.clean_text(text)
        
        # Vectorize (WHY: convert text to numbers for model)
        text_tfidf = self.vectorizer.transform([cleaned])
        
        # Get feature names (WHY: map indices back to actual words)
        feature_names = self.vectorizer.get_feature_names_out()
        
        # Get TF-IDF scores (WHY: word importance in this specific document)
        tfidf_scores = text_tfidf.toarray()[0]
        
        # Get model coefficients (WHY: word importance for fraud detection)
        coefficients = self.model.coef_[0]
        
        # WHY multiply: Find words that are BOTH present AND fraud-indicating
        # Example: "urgent" might have high coefficient, but if it's not in the text, score = 0
        suspicion_scores = tfidf_scores * coefficients
        
        # Get top suspicious features (WHY: show most important fraud indicators)
        top_indices = np.argsort(suspicion_scores)[-top_n:][::-1]
        
        suspicious_keywords = []
        for idx in top_indices:
            # WHY only positive: negative scores indicate legitimacy, not suspicion
            if suspicion_scores[idx] > 0:
                keyword = feature_names[idx]
                score = float(suspicion_scores[idx])
                suspicious_keywords.append((keyword, score))
        
        return suspicious_keywords
    
    def predict(self, text: str) -> dict:
        """
        Predict if job posting is fake
        
        WHY return dict:
        - Flexible return format (can add fields without breaking API)
        - Easy to serialize to JSON
        - Clear field names for API consumers
        
        Returns:
            dict with probability, risk_level, keywords, and explanation
        """
        cleaned = self.clean_text(text)
        
        # WHY check for empty: Graceful handling of invalid input
        if not cleaned:
            return {
                'probability': 0.0,
                'risk_level': 'UNKNOWN',
                'suspicious_keywords': [],
                'explanation': 'No valid text provided for analysis.'
            }
        
        # Vectorize
        text_tfidf = self.vectorizer.transform([cleaned])
        
        # Predict probability (WHY probability not binary: gives confidence level)
        proba = self.model.predict_proba(text_tfidf)[0]
        fraud_probability = float(proba[1])  # Index 1 = fraudulent class
        
        # WHY three risk levels: Actionable guidance for users
        # - LOW: Safe to proceed
        # - MEDIUM: Be cautious, verify company
        # - HIGH: DO NOT APPLY
        if fraud_probability < 0.3:
            risk_level = 'LOW'
            explanation = 'This job posting appears legitimate based on our analysis.'
        elif fraud_probability < 0.7:
            risk_level = 'MEDIUM'
            explanation = 'This job posting shows some suspicious characteristics. Exercise caution and verify the company.'
        else:
            risk_level = 'HIGH'
            explanation = 'This job posting has strong indicators of being fraudulent. We recommend extreme caution.'
        
        # Extract suspicious keywords (WHY: explainability for users)
        keywords = self.extract_suspicious_keywords(text, top_n=5)
        
        return {
            'probability': round(fraud_probability, 4),
            'risk_level': risk_level,
            'suspicious_keywords': [kw[0] for kw in keywords],
            'explanation': explanation
        }

# WHY singleton pattern:
# - Model loading is expensive (CPU + memory)
# - Load once, reuse for all requests (performance)
# - FastAPI startup event ensures this runs before accepting requests
predictor = None

def get_predictor(model_dir: Optional[str] = None):
    """
    Get or create predictor instance (singleton pattern)
    
    WHY singleton:
    - Loading model from disk is slow (~1-2 seconds)
    - Model takes memory (~50MB)
    - Load once at startup, reuse for all requests = better performance
    
    Args:
        model_dir: Optional path to model directory
        
    Returns:
        JobPredictor instance
    """
    global predictor
    if predictor is None:
        predictor = JobPredictor(model_dir=model_dir)
    return predictor
