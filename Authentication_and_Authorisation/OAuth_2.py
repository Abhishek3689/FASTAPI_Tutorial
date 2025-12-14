from fastapi import FastAPI,Depends,HTTPException,status,Form
from fastapi.security import OAuth2PasswordBearer

app=FastAPI()
OAuth2_scheme=OAuth2PasswordBearer(tokenUrl="login")

emp_detail={"Abhishek":{
    "Age":35,
    "Education":"BE",
    "password":"abhi123"
},
"Nitesh":{
    "Age":30,
    "Education":"Post Graduation",
    "password":"nitesh2025"
}}

@app.post("/login")
def login_details(username:str=Form(...),password:str=Form(...)):
    if username in emp_detail:
        if  password==emp_detail[username]['password']:
            return {"access_token":f"token_{username}","token_type":"bearer"}
    raise HTTPException(status_code=400,detail="Invalid Credentials")

def decode_token(token:str):
    if token.startswith('token_'):
        username=token.split("token_")[1]
        if username in emp_detail:
            return emp_detail[username]
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid Authentication"
    )

def get_current_employee(token:str=Depends(OAuth2_scheme)):
    return decode_token(token)


@app.get("/profile")
def get_emp_details(current_user: dict = Depends(get_current_employee)):
    return current_user