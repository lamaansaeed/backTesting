from pydantic import BaseModel

class BacktestRequest(BaseModel):
    symbol: str
    initial_capital: float = 100000