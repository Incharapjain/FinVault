from pydantic import BaseModel

class Budget(BaseModel):
    category: str
    limit: float
