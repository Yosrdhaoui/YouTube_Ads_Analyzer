from flask import Flask
from flask_cors import CORS

def create_app():
    app = Flask(__name__)
    app.config.from_object("app.config.Config")
    CORS(app, resources={r"/api/*": {"origins": "http://localhost:3000"}})

    # Enregistrer les routes
    from app.routes import bp
    app.register_blueprint(bp)

    return app
