from models import Transaction,Customer,Merchant
from sqlalchemy.orm import Session
from fastapi import HTTPException


def add_transaction(session:Session,customer_id:int,merchant_id:int,trans_amount:float):
    customer=session.query(Customer).filter(Customer.id==customer_id).first()
    merchant=session.query(Merchant).filter(Merchant.id==merchant_id).first()
    # creating a new transaction obj in memory(not database) with the given customer,merchant and amount
    t=Transaction(    
        customer_id=customer_id,
        merchant_id=merchant_id,
        trans_amount=trans_amount,
        is_repaid=False
        )
    # here we are commiting the code to do db
    customer.credit_limit -= trans_amount
    company_fee = (merchant.fee_percentage/100) *trans_amount
    merchant.total_earning += trans_amount - company_fee

    session.add(t)
    session.commit()
    return t


# def get_transaction(session:Session):
    # return session.query(Transaction).all()

# fetching all the trnas

def get_transaction(db: Session):
    transactions = db.query(Transaction).all()
    return {"transactions": transactions}

# fetcing trans by id
def get_by_id(db:Session,_id:int):
    return db.query(Transaction).filter(Transaction.id==_id).first()
   

def pay_back(session:Session,transaction_id:int,):
    
# get tarns by id or fetch all
        transaction=session.query(Transaction).filter(Transaction.id == transaction_id).first()
        # if not paidraise an exception with 404
        if not transaction:
            raise HTTPException(status_code=404,detail="transaction not found")
        if transaction.is_repaid:
            raise HTTPException(status=200,detail='transaction paid')
        
        customer = session.query(Customer).filter(Customer.id == transaction.customer_id).first()
        merchant = session.query(Merchant).filter(Merchant.id == transaction.merchant_id).first()
        if not customer:
            raise HTTPException(status_code=404, detail="Customer not found")
        if not merchant:
            raise HTTPException(status_code=404, detail="Merchant not found")
        transaction.is_repaid=True
        

        customer.credit_limit +=transaction.trans_amount
        company_fee = (merchant.fee_percentage/100) * transaction.trans_amount
        merchant.total_earning -= (transaction.trans_amount - company_fee)
        session.commit()
        return transaction


