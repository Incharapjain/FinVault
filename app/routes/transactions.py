from fastapi import APIRouter, Depends
from app.config import db
from app.models.transaction import Transaction
from app.utils.auth_dependency import get_current_user

router = APIRouter()

@router.post("/")
def add_transaction(transaction: Transaction, user: str = Depends(get_current_user)):
    transaction_dict = transaction.dict()
    transaction_dict["user_id"] = user
    db.transactions.insert_one(transaction_dict)
    return {"message": "Transaction added"}

@router.get("/")
def get_transactions(user: str = Depends(get_current_user)):
    transactions = list(db.transactions.find({"user_id": user}, {"_id": 0}))
    return {"transactions": transactions}
