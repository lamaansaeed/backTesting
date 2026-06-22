import yfinance as yf
from sqlalchemy.orm import Session

from models.company import Company
from models.stock_price import StockPrice


STOCKS = [
    "RELIANCE.NS",
    "TCS.NS",
    "INFY.NS",
    "HDFCBANK.NS",
    "ITC.NS"
]


def fetch_and_store_data(db: Session):

    for symbol in STOCKS:

        company = db.query(Company).filter(
            Company.symbol == symbol
        ).first()

        if not company:
            company = Company(
                symbol=symbol,
                company_name=symbol
            )

            db.add(company)
            db.commit()
            db.refresh(company)

        df = yf.download(
            symbol,
            start="2020-01-01",
            progress=False
        )

        for index, row in df.iterrows():

            price = StockPrice(
                company_id=company.id,
                date=index.date(),

                open=float(row["Open"]),
                high=float(row["High"]),
                low=float(row["Low"]),
                close=float(row["Close"]),
                volume=float(row["Volume"])
            )

            db.add(price)

        db.commit()

    return {
        "message": "Data Loaded"
    }