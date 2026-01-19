from app.models.user import User
from app.database import db
import jwt
import datetime
from flask import current_app

class AuthService:
    @staticmethod
    def register_user(username, password, role):
        if User.query.filter_by(username=username).first():
            return None, "User already exists"
        
        user = User(username=username, role=role)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        return user, None

    @staticmethod
    def login_user(username, password):
        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            token = jwt.encode({
                'user_id': user.id,
                'role': user.role,
                'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=24)
            }, current_app.config['SECRET_KEY'], algorithm="HS256")
            return token, None
        return None, "Invalid credentials"
