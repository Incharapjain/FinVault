from fastapi import APIRouter, Depends
from app.config import db
from app.utils.auth_dependency import get_current_user

router = APIRouter()

@router.get("/calculate")
def calculate_tax(user: str = Depends(get_current_user)):
    transactions = list(db.transactions.find({"user_id": user}))
    income = sum(t["amount"] for t in transactions if t["type"] == "income")
    expenses = sum(t["amount"] for t in transactions if t["type"] == "expense")
    taxable_income = income - expenses
    tax = taxable_income * 0.2  # simple flat 20% tax
    return {"taxable_income": taxable_income, "estimated_tax": tax}
