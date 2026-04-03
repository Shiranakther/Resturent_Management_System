from flask import Flask, jsonify, request
from flasgger import Swagger
from routes import menu_blueprint

app = Flask(__name__)
swagger_config = {
    "headers": [],
    "specs": [
        {
            "endpoint": 'apispec_1',
            "route": '/apispec_1.json',
            "rule_filter": lambda rule: True,
            "model_filter": lambda tag: True,
        }
    ],
    "static_url_path": "/flasgger_static",
    "swagger_ui": True,
    "specs_route": "/api/"
}
swagger = Swagger(app, config=swagger_config)

# Register routes
app.register_blueprint(menu_blueprint)

if __name__ == "__main__":
    app.run(port=8001, debug=True, use_reloader=False)
