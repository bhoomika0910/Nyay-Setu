from flask import Flask, jsonify
from flask_cors import CORS

from config import get_config
from models import db

# Initialize Flask app
app = Flask(__name__)
config = get_config()
app.config.from_object(config)

# Enable CORS for all routes
CORS(app)

# Initialize database
db.init_app(app)


@app.route("/health", methods=["GET"])
def health_check():
    return jsonify({"status": "ok"})


def register_blueprints(application: Flask):
    """Placeholder for blueprint registrations in subsequent tasks."""
    # Example: application.register_blueprint(ai_bp, url_prefix="/api/ai")
    return None


def setup_database(application: Flask):
    """Create database tables on startup."""
    with application.app_context():
        db.create_all()


# One-time startup configuration
register_blueprints(app)
setup_database(app)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=config.PORT, debug=config.DEBUG)
