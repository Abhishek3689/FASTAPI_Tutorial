import joblib
from fastapi import FastAPI
import numpy as np
from pydantic import BaseModel

model=joblib.load('E2E_test\Mock_ML\model.joblib')

# result=model.predict(np.array([[6.7,3.5,5.2,2.3]]))

app=FastAPI()


class Features(BaseModel):
    sepal_length:float
    sepal_width:float
    petal_length:float
    petal_width:float
    

@app.post('/predict_iris')
def prediciton(input_features:Features):
    input_array=np.array([[input_features.sepal_length,
                           input_features.sepal_width,
                           input_features.petal_length,
                           input_features.petal_width]])
    result=model.predict(input_array)
    return {'prediction':result[0]}