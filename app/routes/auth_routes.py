from flask import Blueprint, request, jsonify
from app.services.auth_service import AuthService

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    if not data or not data.get('username') or not data.get('password'):
        return jsonify({'error': 'Missing username or password'}), 400
    
    token, error = AuthService.login_user(data['username'], data['password'])
    if error:
        return jsonify({'error': error}), 401
    
    return jsonify({'token': token}), 200

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    if not data or not data.get('username') or not data.get('password') or not data.get('role'):
        return jsonify({'error': 'Missing required fields'}), 400
    
    user, error = AuthService.register_user(data['username'], data['password'], data['role'])
    if error:
        return jsonify({'error': error}), 400
    
    return jsonify({'message': 'User registered successfully', 'user': user.to_dict()}), 201
