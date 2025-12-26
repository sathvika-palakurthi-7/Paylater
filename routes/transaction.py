from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from paylaterdatabase.database import get_db
from pydantic import BaseModel
from services.transaction import add_transaction ,get_transaction,get_by_id,pay_back


class TransactionCreate(BaseModel):

    trans_amount:int
    customer_id:int
    merchant_id:int

# class TransactionRepay(BaseModel):
#     customer_id:int
#     merchant_id:int
#     trans_amount:int

    
    # trans_id:int



router=APIRouter(
    prefix='/transaction',
    tags=['transaction']
)

@router.post('/add-trans')
def create_trans(transaction:TransactionCreate,db:Session=Depends(get_db)):
    db_trans=add_transaction(db,transaction.customer_id,transaction.merchant_id,transaction.trans_amount)
    return db_trans


# **`Depends(get_db)`** means *“FastAPI will automatically create a
#  database session using `get_db`, pass it into this function, and
#  close it after the request finishes.”*

@router.get('/get-trans')
def get_trans(db: Session = Depends(get_db)):
    return get_transaction(db)

# fetching  by id
@router.get('/get-by-id/{_id}')
def get_id(_id:int,db:Session=Depends(get_db)):
    return get_by_id

@router.post('/pay-back')
def pay(transaction_id:int,db:Session=Depends(get_db)):
     return pay_back(db, transaction_id)

