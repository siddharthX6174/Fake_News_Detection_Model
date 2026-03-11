from flask import Blueprint, request, jsonify
from database.db import db
from database.models import PredictionHistory

history_bp = Blueprint('history', __name__, url_prefix='/api/history')

@history_bp.route('/all', methods=['GET'])
def get_all_history():
    """Get all prediction history"""
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        
        pagination = PredictionHistory.query.paginate(page=page, per_page=per_page)
        
        return jsonify({
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page,
            'data': [record.to_dict() for record in pagination.items]
        }), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@history_bp.route('/<int:id>', methods=['GET'])
def get_history(id):
    """Get specific prediction by ID"""
    try:
        record = PredictionHistory.query.get(id)
        
        if not record:
            return jsonify({"error": "Record not found"}), 404
        
        return jsonify(record.to_dict()), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@history_bp.route('/delete/<int:id>', methods=['DELETE'])
@history_bp.route('/<int:id>', methods=['DELETE'])
def delete_history(id):
    """Delete a prediction record"""
    try:
        record = PredictionHistory.query.get(id)
        
        if not record:
            return jsonify({"error": "Record not found"}), 404
        
        db.session.delete(record)
        db.session.commit()
        
        return jsonify({"message": "Record deleted successfully"}), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@history_bp.route('/clear', methods=['DELETE'])
def clear_history():
    """Clear all prediction history"""
    try:
        PredictionHistory.query.delete()
        db.session.commit()
        
        return jsonify({"message": "History cleared successfully"}), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500
