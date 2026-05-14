from flask import Flask
from flask_cors import CORS

from extensions import db, migrate, ma
from api import bp as api_bp

import api.empleados
import models

def create_app():
    app = Flask(__name__)

    # Ajusta usuario/contrase;a/host segun el entorno
    app.config["SQLALCHEMY_DATABASE_URI"] = ("mysql+pymysql://root@localhost/recursos_humanos_db?charset=utf8mb4")
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["JSON_AS_ASCII"] = False


    #Extensiones
    db.init_app(app)
    migrate.init_app(app,db)
    ma.init_app(app)

    #  CORS (abrimos para /api/; ajusta origins segun el front)
    CORS(app, resources={r"/api/*": {"origins": "*"}}) #Raw, texto crudo

    #Blueprints
    app.register_blueprint(api_bp)


    @app.get("/")
    def home():
        return "API de recursos humanos (Flask)"
    return app

if __name__ == "__main__":
    create_app().run(debug=True, port=8080)