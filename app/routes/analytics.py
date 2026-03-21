from fastapi import APIRouter, Depends
from app.config import db
from app.utils.auth_dependency import get_current_user
import pandas as pd

router = APIRouter()

@router.get("/summary")
def summary(user: str = Depends(get_current_user)):
    transactions = list(db.transactions.find({"user_id": user}, {"_id": 0}))
    if not transactions:
        return {"message": "No transactions found"}
    df = pd.DataFrame(transactions)
    summary = df.groupby("category")["amount"].sum().to_dict()
    return {"summary": summary}
