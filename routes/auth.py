from fastapi import APIRouter,HTTPException,Depends
from pydantic import BaseModel
from authentication.jwt_handler import create_access_token
from sqlalchemy.orm import Session
from paylaterdatabase.database import get_db
from models import User



router=APIRouter(prefix='/auth',tags=["Authentication"])



MY_USER = {
    "username": "sathwika",
    "password": "mypassword123"
}

class LoginRequest(BaseModel):
    username:str
    password:str

@router.post("/login")
def login(data: LoginRequest):
    if data.username != MY_USER["username"] or data.password != MY_USER["password"]:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    access_token = create_access_token(data.username)

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }






