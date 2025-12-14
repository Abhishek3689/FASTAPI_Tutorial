import redis
import joblib
import json
import time
import hashlib
from fastapi import FastAPI
from pydantic import BaseModel


start=time.time()
model=joblib.load('Performance_and_optimisation\Caching\ML_Caching\model.joblib')

redis_client=redis.Redis(host='localhost',port=6379,db=0)

class Features(BaseModel):
    sepal_length:float
    sepal_width:float
    petal_length:float
    petal_width:float

    def to_list(self):
        return [self.sepal_length,self.sepal_width,self.petal_length,self.petal_width]
    
    def cache_key(self):
        raw=json.dumps(self.model_dump(),sort_keys=True)
        return f"Predict : {hashlib.sha256(raw.encode()).hexdigest()}"

app=FastAPI()

@app.post('/predict')
def get_prediction(data:Features):
    key=data.cache_key()
    cache_result=redis_client.get(key)
    if cache_result:
        print("Loading from Exisitng Cache")
        end=time.time()
        print(f"Time taken to complete this prediciton is {end-start}")
        return json.loads(cache_result)
    
    
    prediction=model.predict([data.to_list()])[0]
    print("New predcition and saving cache")
    result={'prediction':prediction}
    redis_client.set(key,json.dumps(result),ex=600)
    end=time.time()
    print(f"Time taken to complete this prediciton is {end-start}")
    return result
