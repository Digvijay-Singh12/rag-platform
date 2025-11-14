# app.py
import os
import logging
from pathlib import Path
from flask import Flask, render_template, redirect, url_for, send_from_directory, jsonify

# Optional: load .env in development if python-dotenv is installed
try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass

# Import your API blueprint (thin wrappers in api/routes.py)
from api.routes import api_bp

# Project directories
PROJECT_ROOT = Path(__file__).resolve().parent
TEMPLATES_DIR = PROJECT_ROOT / "templates"
UPLOADS_DIR = PROJECT_ROOT / "uploads"
CHROMA_DIR = PROJECT_ROOT / "chroma_db"

# Ensure required directories exist
UPLOADS_DIR.mkdir(parents=True, exist_ok=True)
CHROMA_DIR.mkdir(parents=True, exist_ok=True)

# Environment-configurable server settings
HOST = os.environ.get("APP_HOST", "0.0.0.0")
PORT = int(os.environ.get("APP_PORT", 5000))
DEBUG = os.environ.get("FLASK_DEBUG", "False").lower() in ("1", "true", "yes")
SECRET_KEY = os.environ.get("FLASK_SECRET_KEY", os.urandom(24).hex())
MAX_CONTENT_LENGTH = int(os.environ.get("MAX_CONTENT_LENGTH", 50 * 1024 * 1024))  # 50 MB default


def create_app() -> Flask:
    """Create and configure the Flask application."""
    app = Flask(__name__, template_folder=str(TEMPLATES_DIR))
    app.config.update(
        SECRET_KEY=SECRET_KEY,
        UPLOAD_FOLDER=str(UPLOADS_DIR),
        CHROMA_PERSIST_DIR=str(CHROMA_DIR),
        MAX_CONTENT_LENGTH=MAX_CONTENT_LENGTH,
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
    )

    # Register API blueprint at /api
    app.register_blueprint(api_bp, url_prefix="/api")

    # Simple health check
    @app.route("/health", methods=["GET"])
    def health():
        return jsonify({"status": "ok"}), 200

    # Serve configuration page
    @app.route("/config", methods=["GET"])
    def config_page():
        # expects templates/config.html to exist
        return render_template("config.html")

    # Serve chat page
    @app.route("/chat", methods=["GET"])
    def chat_page():
        # expects templates/chat.html to exist
        return render_template("chat.html")

    # Root -> redirect to /config for a friendly default
    @app.route("/", methods=["GET"])
    def root():
        return redirect(url_for("config_page"))

    # Simple uploads serving route (development convenience only)
    @app.route("/uploads/<path:filename>", methods=["GET"])
    def uploaded_file(filename):
        # In production, serve uploads via S3 or static server (nginx)
        return send_from_directory(app.config["UPLOAD_FOLDER"], filename, as_attachment=False)

    # Error handlers
    @app.errorhandler(404)
    def handle_404(e):
        # Return JSON for API routes and template or plain for others
        if getattr(e, "code", None) == 404:
            return ("Not found", 404)
        return ("Not found", 404)

    @app.errorhandler(413)
    def handle_413(e):
        return (f"Uploaded file is too large (max {app.config['MAX_CONTENT_LENGTH']} bytes)", 413)

    @app.errorhandler(500)
    def handle_500(e):
        app.logger.exception("Internal server error")
        return ("Internal server error", 500)

    # Logging setup
    if DEBUG:
        app.logger.setLevel(logging.DEBUG)
    else:
        app.logger.setLevel(logging.INFO)

    return app


# Create app
app = create_app()

if __name__ == "__main__":
    app.logger.info("Starting app on %s:%s (debug=%s)", HOST, PORT, DEBUG)
    # For development only; use gunicorn/uwsgi in production
    app.run(host=HOST, port=PORT, debug=DEBUG)
