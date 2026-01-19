from flask import Blueprint, request, jsonify
from app.services.inventory_service import InventoryService
from functools import wraps
import jwt
from flask import current_app

inventory_bp = Blueprint('inventory', __name__)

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

@inventory_bp.route('/parts', methods=['GET'])
@token_required
def get_parts():
    low_stock = request.args.get('low_stock', type=int)
    parts = InventoryService.get_all_parts(low_stock_threshold=low_stock)
    return jsonify([p.to_dict() for p in parts]), 200

@inventory_bp.route('/parts', methods=['POST'])
@token_required
def add_part():
    data = request.get_json()
    required_fields = ['name', 'category', 'price', 'quantity', 'supplier_id']
    if not all(field in data for field in required_fields):
        return jsonify({'error': 'Missing required fields'}), 400
    
    try:
        part = InventoryService.add_spare_part(data)
        return jsonify(part.to_dict()), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@inventory_bp.route('/parts/<int:id>', methods=['PUT'])
@token_required
def update_part(id):
    data = request.get_json()
    part = InventoryService.update_part(id, data)
    if not part:
        return jsonify({'error': 'Part not found'}), 404
    
    return jsonify(part.to_dict()), 200

@inventory_bp.route('/parts/<int:id>', methods=['DELETE'])
@token_required
def delete_part(id):
    success = InventoryService.delete_part(id)
    if not success:
        return jsonify({'error': 'Part not found'}), 404
    
    return jsonify({'message': 'Part deleted successfully'}), 200
