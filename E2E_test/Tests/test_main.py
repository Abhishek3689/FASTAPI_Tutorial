from fastapi.testclient import TestClient
from app.main import app

client=TestClient(app)

def test_bill_end():
    response=client.post('/tax_calculate?amount=100')
    assert response.status_code==200
    assert response.json()=={
        'price':100,
        'total':118
    }