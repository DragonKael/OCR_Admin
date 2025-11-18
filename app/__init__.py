from flask import Flask
from .config import Config

def create_app(config_class=Config):
    app = Flask(__name__, static_folder='../static', template_folder='../templates')
    app.config.from_object(config_class)

    # register blueprints or routes
    from .routes import bp as routes_bp
    app.register_blueprint(routes_bp)

    return app
