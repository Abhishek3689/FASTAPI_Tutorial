import time
from fastapi import FastAPI,Request
from starlette.middleware.base import BaseHTTPMiddleware

app=FastAPI()

class Timer_middleware(BaseHTTPMiddleware):
    async def dispatch(self,request:Request,call_next):
        start_time=time.time()
        response=await call_next(request)
        duration=time.time()-start_time
        print(f"Request :{request.url} processed in {duration:.2f} seconds")
        return response
    

app.add_middleware(Timer_middleware)

@app.get("/home")
def home_page():
    for _ in range(10000000):
        pass
    return {'message':"Welcome to home page"}