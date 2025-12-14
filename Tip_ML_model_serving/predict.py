import joblib
import numpy as np
import pandas as pd
from fastapi import FastAPI,HTTPException
from Tip_ML_model_serving.schemas import output_schema,input_schema
 
model=joblib.load("Tip_ML_model_serving/model.joblib")

app=FastAPI()

@app.get("/")
def home():
    return {"message":"Welcome to Home page"}

@app.post("/predict",response_model=output_schema)
def predict_tip(user_input:input_schema):
    user_data=user_input.model_dump()
    user_df=pd.DataFrame(user_data,index=[0])
    result=model.predict(user_df)
    return output_schema(tip=result)