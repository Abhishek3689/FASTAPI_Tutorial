from fastapi import FastAPI
from app.logic import is_eligible_for_loan
from pydantic import BaseModel

app=FastAPI()

class Customer(BaseModel):
    income:float
    age:int
    status:str
    
@app.post('/loan_status')
def loan_eligibility(customer:Customer):
    eligibility=is_eligible_for_loan(
        income=customer.income,
        age=customer.age,
        status=customer.status
    )
    return {'eligible':eligibility}