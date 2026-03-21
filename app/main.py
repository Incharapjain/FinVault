from fastapi import FastAPI
from app.routes import auth, transactions, budgets, tax, analytics

app = FastAPI(title="FinVault Backend")

@app.get("/")
def root():
    return {"message": "Welcome to FinVault API"}

app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(transactions.router, prefix="/transactions", tags=["Transactions"])
app.include_router(budgets.router, prefix="/budgets", tags=["Budgets"])
app.include_router(tax.router, prefix="/tax", tags=["Tax"])
app.include_router(analytics.router, prefix="/analytics", tags=["Analytics"])
