import logging
import os
from datetime import datetime
import time

start=time.time()
logging_dir="Logging"
filename=datetime.now().strftime("%d-%m-%Y %H_%M_%S")

os.makedirs(logging_dir,exist_ok=True)
filepath=os.path.join(logging_dir,f"{filename}.log")

logging.basicConfig(
    filename=filepath,
    level=logging.INFO,
    format=f"[%(asctime)s %(lineno)d %(levelname)s]: %(message)s"
)

logging.info("Prgram started")
for i in range(1000000):
    pass
end=time.time()

logging.info(f"Time taken to execute the program is {end-start}")