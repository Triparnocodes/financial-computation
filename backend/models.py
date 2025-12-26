from sqlalchemy import Column, Integer, Float
from database import Base

class FinanceInput(Base):
    __tablename__ = "finance_inputs"

    id = Column(Integer, primary_key=True, index=True)
    principal = Column(Float)
    rate = Column(Float)
    years = Column(Integer)
    final_balance = Column(Float)
