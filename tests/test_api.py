def test_health(client):
    assert client.get("/health").get_json() == {"status": "ok"}


def test_shipments_by_customer(client):
    data = client.get("/shipments?customer=Cedar+%26+Pine+Supply").get_json()
    assert data and {d["customer"] for d in data} == {"Cedar & Pine Supply"}


def test_missing_shipment_404(client):
    assert client.get("/shipments/HLF-000000").status_code == 404


def test_quote_ok(client):
    r = client.get("/quote?service=ground&weight_kg=12&origin=2&dest=5")
    assert r.status_code == 200 and r.get_json()["price_usd"] > 0


def test_quote_bad_request(client):
    assert client.get("/quote?service=ground").status_code == 400
