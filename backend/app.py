import os
import sys

# Ensure project root is on sys.path so all modules resolve correctly
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from flask import Flask
from flask_cors import CORS
from routes.api import api
from routes.pages import pages

app = Flask(__name__)
CORS(app)

app.register_blueprint(api)
app.register_blueprint(pages)


@app.before_request
def _boot_registry():
    """Load camera streams from DB on the first request (lazy bootstrap)."""
    global _registry_loaded
    if not _registry_loaded:
        _registry_loaded = True
        try:
            from camera.camera_manager import registry
            registry.load_cameras()
        except Exception as exc:
            app.logger.error(f"Camera registry bootstrap failed: {exc}")


_registry_loaded = False


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False,  # use False so the reloader doesn't double-init streams
        threaded=True,
    )