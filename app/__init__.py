from flask import Flask
from config import Config
from app.database import db

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)

    from app.routes.auth_routes import auth_bp
    app.register_blueprint(auth_bp, url_prefix='/auth')
    
    from app.routes.inventory_routes import inventory_bp
    app.register_blueprint(inventory_bp, url_prefix='/api')

    from app.routes.supplier_routes import supplier_bp
    app.register_blueprint(supplier_bp, url_prefix='/api')

    from app.routes.transaction_routes import transaction_bp
    app.register_blueprint(transaction_bp, url_prefix='/api')

    @app.route('/')
    def index():
        return {"message": "Auto Spare Parts Management System API"}

    return app
