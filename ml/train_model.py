"""
Fake Job Detection - ML Training Pipeline
Trains an explainable NLP model using TF-IDF + Logistic Regression
"""

import pandas as pd
import numpy as np
import pickle
import json
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    roc_auc_score,
    accuracy_score,
    precision_recall_fscore_support
)
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import re
import warnings
warnings.filterwarnings('ignore')

# Download NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)
    
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)

class FakeJobDetector:
    """ML Pipeline for detecting fake job postings"""
    
    def __init__(self):
        self.vectorizer = None
        self.model = None
        self.stop_words = set(stopwords.words('english'))
        
    def clean_text(self, text):
        """Clean and normalize text data"""
        if pd.isna(text):
            return ""
        
        # Convert to lowercase
        text = str(text).lower()
        
        # Remove URLs
        text = re.sub(r'http\S+|www\.\S+', '', text)
        
        # Remove email addresses
        text = re.sub(r'\S+@\S+', '', text)
        
        # Remove special characters and digits
        text = re.sub(r'[^a-zA-Z\s]', ' ', text)
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        
        # Remove stopwords
        tokens = text.split()
        tokens = [word for word in tokens if word not in self.stop_words and len(word) > 2]
        
        return ' '.join(tokens)
    
    def load_and_preprocess_data(self, data_path):
        """Load dataset and perform preprocessing"""
        print("📊 Loading dataset...")
        df = pd.read_csv(data_path)
        
        print(f"✅ Dataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")
        print(f"\n📋 Columns: {list(df.columns)}")
        
        # EDA: Class balance
        print(f"\n⚖️ Class Distribution:")
        print(df['fraudulent'].value_counts())
        fraud_percentage = (df['fraudulent'].sum() / len(df)) * 100
        print(f"Fraudulent jobs: {fraud_percentage:.2f}%")
        
        # EDA: Missing values
        print(f"\n❓ Missing Values:")
        missing = df.isnull().sum()
        missing_pct = (missing / len(df)) * 100
        missing_df = pd.DataFrame({
            'Missing': missing,
            'Percentage': missing_pct
        })
        print(missing_df[missing_df['Missing'] > 0])
        
        # Combine text columns
        print(f"\n🔄 Combining text columns...")
        text_columns = ['title', 'location', 'department', 'company_profile', 
                       'description', 'requirements', 'benefits', 'employment_type',
                       'required_experience', 'required_education', 'industry', 'function']
        
        # Fill NaN with empty string
        for col in text_columns:
            if col in df.columns:
                df[col] = df[col].fillna('')
        
        # Combine all text (weighted importance)
        df['combined_text'] = (
            df['title'].apply(lambda x: x + ' ') * 3 +  # Title is important
            df['company_profile'] + ' ' +
            df['description'] + ' ' +
            df['requirements'] + ' ' +
            df['benefits'] + ' ' +
            df['employment_type'] + ' ' +
            df['required_experience'] + ' ' +
            df['required_education'] + ' ' +
            df['industry'] + ' ' +
            df['function']
        )
        
        # Clean text
        print(f"🧹 Cleaning text data...")
        df['cleaned_text'] = df['combined_text'].apply(self.clean_text)
        
        # Remove rows with empty cleaned text
        df = df[df['cleaned_text'].str.len() > 0]
        print(f"✅ After cleaning: {len(df)} valid samples")
        
        return df
    
    def train(self, X_train, y_train):
        """Train TF-IDF + Logistic Regression model"""
        print(f"\n🔧 Training TF-IDF Vectorizer...")
        self.vectorizer = TfidfVectorizer(
            max_features=5000,
            ngram_range=(1, 2),  # Unigrams and bigrams
            min_df=3,           # Ignore terms appearing in less than 3 docs
            max_df=0.8,         # Ignore terms appearing in more than 80% of docs
            sublinear_tf=True   # Apply sublinear tf scaling
        )
        
        X_train_tfidf = self.vectorizer.fit_transform(X_train)
        print(f"✅ TF-IDF shape: {X_train_tfidf.shape}")
        
        print(f"\n🤖 Training Logistic Regression model...")
        self.model = LogisticRegression(
            class_weight='balanced',  # Handle class imbalance
            max_iter=1000,
            random_state=42,
            solver='lbfgs',
            C=1.0
        )
        
        self.model.fit(X_train_tfidf, y_train)
        print(f"✅ Model trained successfully!")
        
        return X_train_tfidf
    
    def evaluate(self, X_test, y_test):
        """Evaluate model performance"""
        X_test_tfidf = self.vectorizer.transform(X_test)
        
        # Predictions
        y_pred = self.model.predict(X_test_tfidf)
        y_pred_proba = self.model.predict_proba(X_test_tfidf)[:, 1]
        
        # Metrics
        print(f"\n📊 MODEL EVALUATION")
        print("=" * 60)
        
        accuracy = accuracy_score(y_test, y_pred)
        precision, recall, f1, _ = precision_recall_fscore_support(y_test, y_pred, average='binary')
        roc_auc = roc_auc_score(y_test, y_pred_proba)
        
        print(f"Accuracy:  {accuracy:.4f}")
        print(f"Precision: {precision:.4f}")
        print(f"Recall:    {recall:.4f}")
        print(f"F1-Score:  {f1:.4f}")
        print(f"ROC-AUC:   {roc_auc:.4f}")
        
        print(f"\n📋 Classification Report:")
        print(classification_report(y_test, y_pred, target_names=['Legitimate', 'Fraudulent']))
        
        print(f"\n🔢 Confusion Matrix:")
        cm = confusion_matrix(y_test, y_pred)
        print(cm)
        print(f"TN: {cm[0,0]}, FP: {cm[0,1]}")
        print(f"FN: {cm[1,0]}, TP: {cm[1,1]}")
        
        # Top features for fraud detection
        print(f"\n🔍 Top 20 Features Indicating FRAUD:")
        feature_names = self.vectorizer.get_feature_names_out()
        coefficients = self.model.coef_[0]
        
        # Get top fraud indicators (highest positive coefficients)
        top_fraud_idx = np.argsort(coefficients)[-20:][::-1]
        for idx in top_fraud_idx:
            print(f"  • {feature_names[idx]}: {coefficients[idx]:.4f}")
        
        print(f"\n✅ Top 20 Features Indicating LEGITIMACY:")
        top_legit_idx = np.argsort(coefficients)[:20]
        for idx in top_legit_idx:
            print(f"  • {feature_names[idx]}: {coefficients[idx]:.4f}")
        
        return {
            'accuracy': accuracy,
            'precision': precision,
            'recall': recall,
            'f1': f1,
            'roc_auc': roc_auc,
            'confusion_matrix': cm.tolist()
        }
    
    def save_model(self, model_dir='models'):
        """Save trained model and artifacts"""
        model_path = Path(model_dir)
        model_path.mkdir(exist_ok=True)
        
        # Save model
        with open(model_path / 'model.pkl', 'wb') as f:
            pickle.dump(self.model, f)
        print(f"✅ Model saved to {model_path / 'model.pkl'}")
        
        # Save vectorizer
        with open(model_path / 'vectorizer.pkl', 'wb') as f:
            pickle.dump(self.vectorizer, f)
        print(f"✅ Vectorizer saved to {model_path / 'vectorizer.pkl'}")
        
        # Save config
        config = {
            'max_features': 5000,
            'ngram_range': [1, 2],
            'model_type': 'LogisticRegression',
            'class_weight': 'balanced'
        }
        with open(model_path / 'config.json', 'w') as f:
            json.dump(config, f, indent=2)
        print(f"✅ Config saved to {model_path / 'config.json'}")

def main():
    """Main training pipeline"""
    print("=" * 60)
    print("🚀 FAKE JOB DETECTION - ML TRAINING PIPELINE")
    print("=" * 60)
    
    # Initialize detector
    detector = FakeJobDetector()
    
    # Load and preprocess data
    df = detector.load_and_preprocess_data('dataset/fake_job_postings.csv')
    
    # Prepare train-test split
    print(f"\n✂️ Splitting data (80-20 train-test)...")
    X = df['cleaned_text']
    y = df['fraudulent']
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    print(f"Training set: {len(X_train)} samples")
    print(f"Test set: {len(X_test)} samples")
    
    # Train model
    detector.train(X_train, y_train)
    
    # Evaluate model
    metrics = detector.evaluate(X_test, y_test)
    
    # Save model
    print(f"\n💾 Saving model artifacts...")
    detector.save_model()
    
    # Save metrics
    with open('models/metrics.json', 'w') as f:
        json.dump(metrics, f, indent=2)
    
    print(f"\n" + "=" * 60)
    print(f"✅ TRAINING COMPLETE!")
    print(f"=" * 60)
    print(f"\nModel artifacts saved in 'models/' directory:")
    print(f"  • model.pkl")
    print(f"  • vectorizer.pkl")
    print(f"  • config.json")
    print(f"  • metrics.json")

if __name__ == "__main__":
    main()
