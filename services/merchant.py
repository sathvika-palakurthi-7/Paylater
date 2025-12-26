from models import Merchant
from  sqlalchemy.orm import Session

def add_merchant(session:Session,name:str,fee_percentage:float):
    merchant=Merchant(name = name,fee_percentage=fee_percentage)
    session.add(merchant)
    session.commit()
    return merchant

def get_all_merchant(session:Session):
    return session.query(Merchant).all()