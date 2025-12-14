from fastapi import FastAPI
from fastapi.testclient import TestClient
from app.logic import tax_calculate


app=FastAPI()

@app.post('/tax_calculate')
def calculation_tax(amount:float):
    result=tax_calculate(amount)
    return {
        'price':amount,
        'total':result
    }