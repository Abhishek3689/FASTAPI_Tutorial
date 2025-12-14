from passlib.context import CryptContext
from fastapi import HTTPException

pwd_context=CryptContext(schemes=['argon2'],deprecated='auto')

emp_detail={"Abhishek":{
    "Age":35,
    "Education":"BE",
    "hashed_pwd":pwd_context.hash("abhi123")
},
"Nitesh":{
    "Age":30,
    "Education":"Post Graduation",
    "hashed_pwd":pwd_context.hash("nitesh2025")
}}

def get_user(username:str):
    if username in emp_detail:
        return  emp_detail.get(username)
    raise HTTPException(status_code=400,detail="uername Not found")

def verify_password(plain_pwd,hashed_pwd):
    return pwd_context.verify(plain_pwd,hashed_pwd)