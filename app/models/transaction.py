from pydantic import BaseModel
from typing import Optional

class Transaction(BaseModel):
    type: str   # "income" or "expense"
    category: str
    amount: float
    date: str
    description: Optional[str] = None
