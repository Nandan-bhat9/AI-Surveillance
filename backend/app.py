from flask import Flask
from flask_cors import CORS
from routes.api import api
from routes.pages import pages

app = Flask(__name__)
CORS(app)

app.register_blueprint(api)

app.register_blueprint(pages)


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )