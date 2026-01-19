from flask import Blueprint, request, jsonify
from app.services.transaction_service import TransactionService
from functools import wraps
import jwt
from flask import current_app

transaction_bp = Blueprint('transaction', __name__)

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        if 'Authorization' in request.headers:
            token = request.headers['Authorization'].split(" ")[1]
        
        if not token:
            return jsonify({'message': 'Token is missing!'}), 401
        
        try:
            data = jwt.decode(token, current_app.config['SECRET_KEY'], algorithms=["HS256"])
        except:
            return jsonify({'message': 'Token is invalid!'}), 401
        
        return f(*args, **kwargs)
    return decorated

@transaction_bp.route('/transactions', methods=['POST'])
@token_required
def create_transaction():
    data = request.get_json()
    if not data or not data.get('spare_part_id') or not data.get('quantity'):
        return jsonify({'error': 'Missing required fields'}), 400
    
    transaction, error = TransactionService.process_transaction(data)
    if error:
        return jsonify({'error': error}), 400
    
    return jsonify(transaction.to_dict()), 201

@transaction_bp.route('/transactions', methods=['GET'])
@token_required
def get_transactions():
    transactions = TransactionService.get_all_transactions()
    return jsonify([t.to_dict() for t in transactions]), 200
