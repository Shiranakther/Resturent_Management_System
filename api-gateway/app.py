import utils.clients
import utils.http_session
import utils.transport
import utils.session
from flask import Flask
from flasgger import Swagger
from routes import gateway_blueprint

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
swagger = Swagger(app, config=swagger_config, template={
    "info": {
        "title": "API Gateway - Restaurant System",
        "version": "1.0.0"
    }
})

app.register_blueprint(gateway_blueprint)

if __name__ == "__main__":
    app.run(port=8000, debug=True, use_reloader=False)
