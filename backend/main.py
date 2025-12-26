from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from database import SessionLocal, engine
from models import FinanceInput, Base
from graph import build_graph

Base.metadata.create_all(bind=engine)

app = FastAPI()
graph_app = build_graph()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------
# Request Schema
# -------------------------
class CalculationRequest(BaseModel):
    principal: float
    rate: float
    years: int


@app.post("/calculate")
def calculate(data: CalculationRequest):
    db = SessionLocal()

    initial_state = {
        "balance": data.principal,
        "rate": data.rate,
        "year": 1,
        "max_years": data.years,
        "interest": 0.0,
        "logs": []
    }

    final_state = graph_app.invoke(initial_state)

    record = FinanceInput(
        principal=data.principal,
        rate=data.rate,
        years=data.years,
        final_balance=final_state["balance"]
    )

    db.add(record)
    db.commit()
    db.close()

    return {
        "final_balance": final_state["balance"],
        "logs": final_state["logs"]
    }


# ✅ VERY IMPORTANT: BLANK LINE + COMMENT
# -------------------------
# History endpoint
# -------------------------

@app.get("/history")
def get_history():
    db = SessionLocal()
    records = db.query(FinanceInput).all()
    db.close()
    return records