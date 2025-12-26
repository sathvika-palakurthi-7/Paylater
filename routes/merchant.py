from fastapi import FastAPI,APIRouter,Depends
from sqlalchemy.orm import Session
from services.merchant import add_merchant,get_all_merchant
from paylaterdatabase.database import get_db
from models import Merchant
from pydantic import BaseModel


router=APIRouter(
    prefix='/merchant',
    tags=['merchant'],
)

class MerchantCreate(BaseModel):
    name:str
    fee_percentage :float
    
    # transaction:float



@router.post('/insert-data')
def create_merchant(merchant:MerchantCreate,db:Session=Depends(get_db)):
    db_merchant=add_merchant(db,merchant.name,merchant.fee_percentage)
    return db_merchant

@router.get('/get-data')
def get_merchant(db:Session=Depends(get_db)):
    return get_all_merchant