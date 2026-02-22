from flask import Flask
from flask_mysqldb import MySQL
from config import Config

mysql = MySQL()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    mysql.init_app(app)

    from app.routes import main
    app.register_blueprint(main)

    # Start the daily scheduler
    from app.scheduler import start_scheduler
    start_scheduler(app)

    return app