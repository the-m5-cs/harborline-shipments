from flask import Flask, abort, jsonify, request

from . import db, eta, pricing, repository


def create_app(conn=None) -> Flask:
    app = Flask(__name__)
    if conn is None:
        conn = db.connect()
        db.load_csv(conn)
    app.config["DB"] = conn

    @app.get("/health")
    def health():
        return {"status": "ok"}

    @app.get("/shipments")
    def list_shipments():
        customer = request.args.get("customer", "")
        rows = repository.search_by_customer(app.config["DB"], customer)
        return jsonify([s.to_dict() for s in rows])

    @app.get("/shipments/<shipment_id>")
    def get_shipment(shipment_id):
        s = repository.get(app.config["DB"], shipment_id)
        if s is None:
            abort(404)
        return s.to_dict()

    @app.get("/quote")
    def get_quote():
        try:
            service = request.args["service"]
            weight = float(request.args["weight_kg"])
            o, d = int(request.args["origin"]), int(request.args["dest"])
            price = pricing.quote(service, weight, o, d)
            due = eta.estimate_delivery(service, o, d)
        except (KeyError, ValueError) as exc:
            return {"error": str(exc)}, 400
        return {"price_usd": price, "estimated_delivery": due.isoformat()}

    return app


if __name__ == "__main__":
    create_app().run(host="0.0.0.0", port=8080, debug=True)
