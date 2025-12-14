from fastapi import FastAPI,HTTPException
from fastapi import Security
from fastapi.security import APIKeyHeader
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from pydantic import BaseModel
import os
load_dotenv()
import uvicorn


api_key_header=APIKeyHeader(name="x-api-key")

keys=["first_key",'seond_key','third_key','fourth_key']

def verify_key(key:str=Security(api_key_header)):
    if key not in keys:
        raise HTTPException(status_code=401,detail="Invalid API Key")
    return key

llm=ChatGroq(model="llama-3.1-8b-instant")

class Prompt(BaseModel):
    user_msg:str

class response(BaseModel):
    response:str
    
app=FastAPI()

@app.get("/")
def home_page():
    return {"messages":"Welcom to Home Page"}

@app.post("/response")
def llm_respone(user_input:Prompt,key: str = Security(verify_key)):
    result=llm.invoke(user_input.user_msg)
    return result.content

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )


