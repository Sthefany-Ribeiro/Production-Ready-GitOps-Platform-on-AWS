def test_health_returns_alive(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "alive"}