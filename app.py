from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_wtf.csrf import CSRFProtect

# Initialize extensions
db = SQLAlchemy()
csrf = CSRFProtect()


def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'replace-with-secure-key'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///facefind.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # Initialize extensions
    db.init_app(app)
    csrf.init_app(app)

    # Register blueprints (to be created)
    # from .routes.auth_routes import auth_bp
    # app.register_blueprint(auth_bp)
    # from .routes.dashboard_routes import dashboard_bp
    # app.register_blueprint(dashboard_bp)

    return app
