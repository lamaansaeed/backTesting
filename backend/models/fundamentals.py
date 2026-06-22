from sqlalchemy import Column, Integer, Float
from database import Base

class Fundamental(Base):
    __tablename__ = "fundamentals"

    id = Column(Integer, primary_key=True)

    roe = Column(Float)
    roce = Column(Float)
    pe = Column(Float)