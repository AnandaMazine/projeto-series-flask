from flask import Flask
from flasgger import Swagger
from flask_cors import CORS

from routes.series_routes import series_bp

app = Flask(__name__)

CORS(app)

swagger_config = {
    "headers": [],
    "specs": [
        {
            "endpoint": "apispec",
            "route": "/apispec.json",
        }
    ],
    "static_url_path": "/flasgger_static",
    "swagger_ui": True,
    "specs_route": "/apidocs/"
}

swagger_template = {
    "info": {
        "title": "API Catálogo de Séries",
        "description": "API Full Stack para gerenciamento de séries!",
        "version": "1.0.0"
    }
}

Swagger(app, config=swagger_config, template=swagger_template)

app.register_blueprint(series_bp)

if __name__ == "__main__":
    app.run(debug=True)