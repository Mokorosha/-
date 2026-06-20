import random
import time
from datetime import datetime
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class NameRequest(BaseModel):
    name: str

@app.get("/api/status")
def status():
    return {"status": "API is working"}

@app.get("/api/pc")
def pc_state():
    # uptime с момента запуска API (приблизительно)
    uptime_seconds = time.time() - start_time
    uptime = str(datetime.timedelta(seconds=int(uptime_seconds)))
    return {
        "uptime": uptime,
        "current_time": datetime.now().isoformat()
    }

@app.get("/api/random-number")
def random_number():
    return {"random_number": random.randint(1, 1000)}

@app.get("/api/sayhello")
def say_hello(data: NameRequest):
    return {"greeting": f"Привет, {data.name}"}

start_time = time.time()


import uvicorn
uvicorn.run(app, host="127.0.0.1", port=8000)