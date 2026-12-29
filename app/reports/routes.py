from flask import Blueprint, jsonify, request

from app.reports import queries

bp = Blueprint("reports", __name__, url_prefix="/reports")


@bp.get("/orders")
def orders():
    return jsonify(queries.orders_by_status(request.args.get("status", "open")))
