from sqlalchemy.orm import Session

from models.company import Company
from models.stock_price import StockPrice
from services.metrics import (
    calculate_cagr,
    calculate_max_drawdown
)


def run_backtest(
    symbol: str,
    initial_capital: float,
    db: Session
):

    company = (
        db.query(Company)
        .filter(Company.symbol == symbol)
        .first()
    )

    if not company:
        return {"error": "Company not found"}

    prices = (
        db.query(StockPrice)
        .filter(StockPrice.company_id == company.id)
        .order_by(StockPrice.date)
        .all()
    )

    if len(prices) == 0:
        return {"error": "No data"}

    first_price = prices[0].close
    last_price = prices[-1].close

    shares = initial_capital / first_price

    equity_curve = []

    for p in prices:
        equity_curve.append(shares * p.close)

    final_value = equity_curve[-1]

    total_return = (
        (final_value - initial_capital)
        / initial_capital
    ) * 100

    years = (
        (prices[-1].date - prices[0].date).days
        / 365
    )

    cagr = calculate_cagr(
        initial_capital,
        final_value,
        years
    )

    max_drawdown = calculate_max_drawdown(
        equity_curve
    )

    return {
        "symbol": symbol,
        "initial_capital": round(initial_capital, 2),
        "final_value": round(final_value, 2),
        "total_return": round(total_return, 2),
        "cagr": round(cagr, 2),
        "max_drawdown": round(max_drawdown, 2)
    }