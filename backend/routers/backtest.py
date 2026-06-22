from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from schemas.request import BacktestRequest
from services.backtester import run_backtest
from database import get_db
from services.fetch_data import fetch_and_store_data

router = APIRouter(
    prefix="/backtest",
    tags=["Backtest"]
)

@router.get("/fetch")
def fetch_data(
    db: Session = Depends(get_db)
):
    return fetch_and_store_data(db)


@router.post("/run")
def backtest(
    request: BacktestRequest,
    db: Session = Depends(get_db)
):
    return run_backtest(
        request.symbol,
        request.initial_capital,
        db
    )