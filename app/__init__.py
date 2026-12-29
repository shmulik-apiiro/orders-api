from flask import Flask

from app.reports.routes import bp as reports_bp


def create_app(db_path="orders.db"):
    app = Flask(__name__)
    app.config["DB_PATH"] = db_path
    app.register_blueprint(reports_bp)
    return app
