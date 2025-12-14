from fastapi import FastAPI,Depends,Security,HTTPException
from fastapi.security import OAuth2PasswordBearer,OAuth2PasswordRequestForm
from JWT_Auth.auth import create_access_token,verify_token
from JWT_Auth.utils import verify_password,get_user
from JWT_Auth.model_schema import user_DB


app=FastAPI()

Oauth_scheme=OAuth2PasswordBearer(tokenUrl="token")

@app.post('/token')
def login_user(form_data:OAuth2PasswordRequestForm=Depends()):
    user_info = get_user(form_data.username)

    if not user_info:
        raise HTTPException(status_code=400,detail="Username not found")
    if not verify_password(form_data.password,user_info['hashed_pwd']):
        raise HTTPException(status_code=400,detail="Invalid Password")
    
    access_token=create_access_token(data={'sub':form_data.username})
    return {"access_token":access_token,"token_type":'bearer'}

@app.get('/users')
def get_user(token:str=Depends(Oauth_scheme)):
    username=verify_token(token)
    return {'user_name':username}

