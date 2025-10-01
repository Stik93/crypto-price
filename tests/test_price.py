from app import create_app

def test_price_endpoint():
    app = create_app()
    client = app.test_client()
    response = client.get("/price/bitcoin")
    assert response.status_code == 200
