from flask import Flask
from flasgger import Swagger
from flask_cors import CORS

from routes.series_routes import series_bp

app = Flask(__name__)

CORS(app)

Swagger(app)

app.register_blueprint(series_bp)

if __name__ == "__main__":
    app.run(debug=True)