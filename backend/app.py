from fastapi import FastAPI
from routers.backtest import router
from database import engine,Base
from models import *


Base.metadata.create_all(bind=engine)
app = FastAPI()

app.include_router(router)

@app.get("/")
def home():
    return {"message": "Backtesting API Running"}