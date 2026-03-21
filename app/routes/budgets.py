from fastapi import APIRouter, Depends
from app.config import db
from app.models.budget import Budget
from app.utils.auth_dependency import get_current_user

router = APIRouter()

@router.post("/")
def set_budget(budget: Budget, user: str = Depends(get_current_user)):
    db.budgets.update_one(
        {"user_id": user, "category": budget.category},
        {"$set": {"limit": budget.limit}},
        upsert=True
    )
    return {"message": "Budget set"}

@router.get("/")
def get_budgets(user: str = Depends(get_current_user)):
    budgets = list(db.budgets.find({"user_id": user}, {"_id": 0}))
    return {"budgets": budgets}
