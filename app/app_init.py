from flask import Flask
# from app.config import Config

from app.routes.student_routes import student_bp


def create_app():

    app = Flask(__name__)

    #Load configuration
    # app.config.from_object(Config)

    #Connect MongoDB
    # connect(
    #     host = Config.MONGO_URI
        # db = Config.MONGO_DB,
        # host = Config.MONGO_HOST,
        # port = Config.MONGO_PORT,
        # username = Config.MONGO_USER,
        # password = Config.MONGO_PASSWORD
    # )


    #Register Blueprint
    app.register_blueprint(
        student_bp,
        url_prefix = "/api/v1"
    )

    return app