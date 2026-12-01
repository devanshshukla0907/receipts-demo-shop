def test_create_and_read_order(client):
    resp = client.post("/orders", json={
        "email": "a@example.com",
        "items": [{"sku": "MUG", "quantity": 2, "price": "7.50"}],
        "coupon": "WELCOME10",
    })
    assert resp.status_code == 201
    order_id = resp.get_json()["id"]
    got = client.get(f"/orders/{order_id}").get_json()
    assert got["email"] == "a@example.com"
    assert got["total"] == "16.20"


def test_unknown_order_404(client):
    assert client.get("/orders/999").status_code == 404


def test_bad_coupon_400(client):
    resp = client.post("/orders", json={"email": "a@example.com", "coupon": "FREE"})
    assert resp.status_code == 400
