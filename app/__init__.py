from flask import Flask
from app.routes.properties import properties_bp

def create_app():
    app = Flask(__name__)
    app.register_blueprint(properties_bp)

    @app.route('/status')
    def status():
        return { "status": "OK" }, 200

    return app