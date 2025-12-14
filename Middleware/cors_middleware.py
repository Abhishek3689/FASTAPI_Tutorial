from fastapi import FastAPI,requests
from fastapi.middleware.cors import CORSMiddleware

app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=['https://my-frontend.com', 'http://localhost:3000',"http://127.0.0.1:8000"],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*']
)

@app.get("/items")
def get_items():
    return {"Message":"CORS Works"}