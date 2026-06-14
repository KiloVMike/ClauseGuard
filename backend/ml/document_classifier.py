"""Document type classifier."""
import os
import json
import joblib
from pathlib import Path
from typing import List, Optional
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import SVC
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import classification_report, accuracy_score

from core.config import ML_MODELS_DIR

# Training data for document type classification
DOC_TYPE_TRAINING_DATA = [
    # Loan agreements
    ("This Loan Agreement sets forth the terms of borrowing principal amount interest rate repayment schedule monthly installments", "loan"),
    ("Borrower agrees to repay the loan amount with interest over the specified term of 60 months", "loan"),
    ("The annual percentage rate APR for this loan is 8.5% fixed for the duration", "loan"),
    ("Monthly installment payments of $850 shall be made on the first of each month", "loan"),
    ("Personal loan agreement between lender and borrower for principal sum of $25,000", "loan"),
    ("Mortgage loan for property located at 123 Main Street with 30-year term", "loan"),
    ("Auto loan financing for vehicle purchase with 5-year repayment term", "loan"),
    ("Student loan disbursement agreement with income-driven repayment options", "loan"),
    ("Promissory note for borrowed funds with quarterly payment schedule", "loan"),
    ("Home equity line of credit HELOC agreement with variable draw period", "loan"),
    
    # Lease agreements
    ("This Lease Agreement is for rental of the property located at 456 Oak Avenue", "lease"),
    ("Tenant agrees to pay monthly rent of $2000 for the residential premises", "lease"),
    ("Security deposit of one month rent is required prior to occupancy", "lease"),
    ("Landlord shall maintain the property in habitable condition throughout tenancy", "lease"),
    ("Commercial lease for office space comprising 5000 square feet", "lease"),
    ("Equipment lease agreement for industrial machinery with maintenance clause", "lease"),
    ("Vehicle lease with mileage limits and wear and tear provisions", "lease"),
    ("Apartment rental agreement with utilities included in monthly payment", "lease"),
    ("Sublease agreement between primary tenant and subtenant for remainder of term", "lease"),
    ("Triple net lease NNN for commercial property with tenant responsible for expenses", "lease"),
    
    # Credit card agreements
    ("This Credit Card Agreement governs the use of your credit card account and all transactions", "credit_card"),
    ("Minimum payment of 2% of outstanding balance or $25 whichever is greater is due monthly", "credit_card"),
    ("Cash advance APR is 24.99% with a 3% transaction fee minimum $10", "credit_card"),
    ("Credit limit may be adjusted based on account history and creditworthiness", "credit_card"),
    ("Rewards program offers 1.5% cash back on all purchases made with the card", "credit_card"),
    ("Balance transfer offer with 0% APR for 12 months and 3% transfer fee", "credit_card"),
    ("Foreign transaction fee of 3% applies to purchases made outside the country", "credit_card"),
    ("Annual fee of $95 waived for first year cardmember benefit", "credit_card"),
    ("Purchase APR ranges from 15.99% to 23.99% based on creditworthiness", "credit_card"),
    ("Credit card cardholder agreement for platinum rewards visa account", "credit_card"),
]


class DocumentTypeClassifier:
    """Classifier for document types (loan, lease, credit_card)."""
    
    def __init__(self):
        self.model_path = ML_MODELS_DIR / "doc_type_classifier.joblib"
        self.metrics_path = ML_MODELS_DIR / "doc_type_classifier_metrics.json"
        self.pipeline = None
        self.is_trained = False
        self.metrics = {}
    
    def train(self, custom_data: Optional[List[tuple]] = None) -> dict:
        """Train the classifier."""
        data = custom_data if custom_data else DOC_TYPE_TRAINING_DATA
        
        texts = [t[0] for t in data]
        labels = [t[1] for t in data]
        
        # Create pipeline
        self.pipeline = Pipeline([
            ('tfidf', TfidfVectorizer(
                ngram_range=(1, 2),
                max_features=1000,
                stop_words='english'
            )),
            ('clf', SVC(kernel='linear', probability=True, random_state=42))
        ])
        
        # Train-test split
        X_train, X_test, y_train, y_test = train_test_split(
            texts, labels, test_size=0.2, random_state=42, stratify=labels
        )
        
        # Train
        self.pipeline.fit(X_train, y_train)
        
        # Evaluate
        y_pred = self.pipeline.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        
        # Cross-validation
        cv_scores = cross_val_score(self.pipeline, texts, labels, cv=3)
        
        self.metrics = {
            'accuracy': float(accuracy),
            'cv_mean': float(cv_scores.mean()),
            'cv_std': float(cv_scores.std()),
            'train_size': len(X_train),
            'test_size': len(X_test),
            'report': classification_report(y_test, y_pred, output_dict=True)
        }
        
        self.is_trained = True
        return self.metrics
    
    def predict(self, text: str) -> dict:
        """Predict document type."""
        if not self.is_trained:
            self.load_or_train()
        
        prediction = self.pipeline.predict([text])[0]
        probabilities = self.pipeline.predict_proba([text])[0]
        classes = self.pipeline.classes_
        
        prob_dict = {cls: float(prob) for cls, prob in zip(classes, probabilities)}
        
        return {
            'type': prediction,
            'confidence': float(max(probabilities)),
            'probabilities': prob_dict
        }
    
    def save(self):
        """Save the model using joblib (safer than pickle)."""
        if not self.is_trained:
            raise ValueError("Model not trained")
        
        # Save model with joblib
        joblib.dump(self.pipeline, self.model_path)
        
        # Save metrics as JSON
        with open(self.metrics_path, 'w') as f:
            json.dump(self.metrics, f, indent=2, default=str)
    
    def load(self) -> bool:
        """Load the model."""
        if not self.model_path.exists():
            return False
        
        try:
            self.pipeline = joblib.load(self.model_path)
            if self.metrics_path.exists():
                with open(self.metrics_path, 'r') as f:
                    self.metrics = json.load(f)
            else:
                self.metrics = {}
            self.is_trained = True
            return True
        except Exception as e:
            print(f"Error loading model: {e}")
            return False
    
    def load_or_train(self):
        """Load or train."""
        if not self.load():
            self.train()
            self.save()


# Global instance - initialized to None with type hint
_classifier: Optional[DocumentTypeClassifier] = None


def get_doc_type_classifier() -> DocumentTypeClassifier:
    """Get the classifier instance."""
    global _classifier
    if _classifier is None:
        _classifier = DocumentTypeClassifier()
        _classifier.load_or_train()
    return _classifier


def classify_document_type(text: str) -> dict:
    """Classify the type of a document."""
    classifier = get_doc_type_classifier()
    return classifier.predict(text)
