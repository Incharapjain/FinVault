from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.config import db
from app.utils.security import create_token, hash_password, verify_password

router = APIRouter()

class UserRegister(BaseModel):
    username: str
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

@router.post("/register")
def register(user: UserRegister):
    if db.users.find_one({"username": user.username}):
        raise HTTPException(status_code=400, detail="User already exists")
    hashed_pw = hash_password(user.password)
    db.users.insert_one({"username": user.username, "password": hashed_pw})
    return {"message": "User registered successfully"}

@router.post("/login")
def login(user: UserLogin):
    db_user = db.users.find_one({"username": user.username})
    if not db_user or not verify_password(user.password, db_user["password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_token({"sub": user.username})
    return {"access_token": token}
