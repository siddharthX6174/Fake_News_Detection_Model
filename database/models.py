from database.db import db
from datetime import datetime

class PredictionHistory(db.Model):
    """Model to store prediction history"""
    __tablename__ = 'prediction_history'
    
    id = db.Column(db.Integer, primary_key=True)
    text = db.Column(db.Text, nullable=False)
    prediction = db.Column(db.String(10), nullable=False)  # FAKE or REAL
    confidence = db.Column(db.Float, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.id,
            'text': self.text[:100] + '...' if len(self.text) > 100 else self.text,
            'prediction': self.prediction,
            'confidence': self.confidence,
            'created_at': self.created_at.isoformat()
        }
