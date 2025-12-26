from fastapi import FastAPI,APIRouter,Depends
# from paylaterdatabase.database import SessionMaker
# from models import Customer
from pydantic import BaseModel,EmailStr
from models import Customer
from paylaterdatabase.database import get_db
from services.customer import add_customer, get_all_customer
from authentication.verify import get_current_user


from sqlalchemy.orm import Session



router = APIRouter(
    prefix='/customer',
    tags=['customer'],
)


class CustomerCreate(BaseModel):
    
    name:str
    email:EmailStr
    credit_limit:int 


@router.post('/insert_customer')
def create_customer(customer:CustomerCreate,db: Session=Depends(get_db)):
    db_customer= add_customer(db,customer.name,customer.email,customer.credit_limit)
    return db_customer

@router.get('/get_customer')
def get_customer(db:Session=Depends(get_db)):
    return get_all_customer(db)


@router.get("/customers")
def get_customers(user=Depends(get_current_user)):
    return {"msg": "Authorized"}

    
    


