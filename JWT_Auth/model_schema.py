from pydantic import BaseModel


class user_details(BaseModel):
    username:str
    password:str

class user_DB(user_details):
    hashed_pwd:str