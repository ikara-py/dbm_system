
from fastapi import Depends, FastAPI
from sqlalchemy import text
from sqlalchemy.orm import Session
from app.modules.transactions.models import Transaction, Deposit, Withdrawal, Transfer
from app.core.database import Base, get_db
from app.modules.users.models import Assignment, Role, User
from app.modules.accounts.models import Account

app = FastAPI(
    title="Digital Banking Management System",
    description="REST API for managing banking operations.",
    version="0.1.0",
)


@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "ok"}


@app.get("/health/database", tags=["Health"])
def database_health_check(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))

    return {"database": "connected"}

@app.get("/debug/models", tags=["Dev"])
def check_models():
    return {
        "tables": list(Base.metadata.tables.keys())
    }
