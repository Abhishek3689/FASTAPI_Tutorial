import redis

r=redis.Redis(host='localhost',port=6379,db=0)

try:
    if r.ping():
        print("Connection is succesful")

except redis.ConnectionError:
    print("Redis Connection Failed")

r.set('framework','Fastapi')
value=r.get('framework')

print(f"soted Value for framework :{value.decode()}")