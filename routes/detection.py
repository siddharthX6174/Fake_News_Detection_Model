from flask import Blueprint, request, jsonify
from models.predict import predict_news
from database.db import db
from database.models import PredictionHistory

detection_bp = Blueprint('detection', __name__, url_prefix='/api/detection')

@detection_bp.route('/predict', methods=['POST'])
def predict():
    """
    Predict if article is FAKE or REAL
    
    Request JSON:
    {
        "text": "article content here"
    }
    
    Response:
    {
        "prediction": "FAKE" or "REAL",
        "confidence": 95.5
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'text' not in data:
            return jsonify({"error": "Missing 'text' field in request"}), 400
        
        article_text = data.get('text', '').strip()
        
        if not article_text:
            return jsonify({"error": "Text cannot be empty"}), 400
        
        # Get prediction
        result = predict_news(article_text)
        
        # Save to database
        prediction_record = PredictionHistory(
            text=article_text,
            prediction=result['prediction'],
            confidence=result['confidence']
        )
        db.session.add(prediction_record)
        db.session.commit()
        
        return jsonify(result), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500
