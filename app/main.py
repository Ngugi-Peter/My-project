from dotenv import load_dotenv

load_dotenv() 
from dotenv import load_dotenv

load_dotenv()  

from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.scheduler.scheduler import start_scheduler, scheduler


@asynccontextmanager
async def lifespan(app: FastAPI):
    start_scheduler()       
    yield                   
    scheduler.shutdown()    


app = FastAPI(lifespan=lifespan)


@app.get("/")
def health_check():
    return {"status": "running"}

from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.scheduler.scheduler import start_scheduler, scheduler


@asynccontextmanager
async def lifespan(app: FastAPI):
    start_scheduler()       

from dotenv import load_dotenv

load_dotenv()  

from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.scheduler.scheduler import start_scheduler, scheduler


@asynccontextmanager
async def lifespan(app: FastAPI):
    start_scheduler()       
    yield                   
    scheduler.shutdown()    


app = FastAPI(lifespan=lifespan)


@app.get("/")
def health_check():
    return {"status": "running"}    yield                   
    scheduler.shutdown()    


app = FastAPI(lifespan=lifespan)


@app.get("/")
def health_check():
    return {"status": "running"}