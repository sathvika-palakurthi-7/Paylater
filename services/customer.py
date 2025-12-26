from models import Customer
from sqlalchemy.orm import Session


# /session is a db connection used to perform opertaions like read/write

def add_customer(session:Session,name:str,email:str,credit_limit:float):
    customer=Customer(name=name,email=email,credit_limit=credit_limit)
    # “This object should be inserted into the database
    session.add(customer)
    # If commit is not done → data will not be saved.
    session.commit()
    return customer


def get_all_customer(session:Session):
    return session.query(Customer).all()


# To perform database operations:
# session.add(customer)
# session.commit()
# session.query(Customer).all()


# \\wsl.localhost\Ubuntu-24.04\home\sathwika07\paylater\services\customer.py