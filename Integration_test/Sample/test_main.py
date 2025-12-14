from fastapi.testclient import TestClient
from app.main import app

client=TestClient(app)

def test_eligibility_pass():
    payload={
        'income':60000,
        'age':25,
        'status':'employed'
    }
    response=client.post('/loan_status',json=payload)
    assert response.status_code==200
    assert response.json()=={'eligible':True}

def test_eligibility_fail():
    payload={
        'income':45000,
        'age':25,
        'status':'enemployed'
    }
    response=client.post('/loan_status',json=payload)
    assert response.status_code==200
    assert response.json()=={'eligible':False}