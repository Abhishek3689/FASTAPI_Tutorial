from fastapi import FastAPI,HTTPException
from fastapi.security import APIKeyHeader
from fastapi import Security
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

llm=ChatGroq(model="llama-3.1-8b-instant")

keys=['first_key','second_key']

app=FastAPI()

api_key_header=APIKeyHeader(name="secret_key")

def verify_key(key:str=Security(api_key_header)):
    if key not in keys:
        raise HTTPException(status_code=400,detail="Invalid Key")
    return key


@app.post("/llm_response")
def llm_response_fun(user_input:str,key:str=Security(verify_key)):
    response=llm.invoke(user_input)
    return response.content

