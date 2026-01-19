from flask import Blueprint, request, jsonify
from app.services.supplier_service import SupplierService
from functools import wraps
import jwt
from flask import current_app

supplier_bp = Blueprint('supplier', __name__)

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

@supplier_bp.route('/suppliers', methods=['GET'])
@token_required
def get_suppliers():
    suppliers = SupplierService.get_all_suppliers()
    return jsonify([s.to_dict() for s in suppliers]), 200

@supplier_bp.route('/suppliers', methods=['POST'])
@token_required
def add_supplier():
    data = request.get_json()
    if not data or not data.get('name'):
        return jsonify({'error': 'Name is required'}), 400
    
    supplier = SupplierService.create_supplier(data)
    return jsonify(supplier.to_dict()), 201

@supplier_bp.route('/suppliers/<int:id>', methods=['PUT'])
@token_required
def update_supplier(id):
    data = request.get_json()
    supplier = SupplierService.update_supplier(id, data)
    if not supplier:
        return jsonify({'error': 'Supplier not found'}), 404
    
    return jsonify(supplier.to_dict()), 200
