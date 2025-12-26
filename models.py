from sqlalchemy import Column, Integer, VARCHAR, Float, ForeignKey,Boolean,String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship

Base = declarative_base()


# This folder contains the database schema written using SQLAlchemy ORM.
# This is where you define Customer, Merchant, Transaction as Python classes that map to database tables.
# blue print of your db

class Merchant(Base):
    __tablename__ = "merchant"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(VARCHAR(100))
    fee_percentage = Column(Float, nullable=False, default=0)
    total_earning=Column(Float,nullable = False,default = 0)
    

    # matches Transaction.merchant (below)
    transactions = relationship("Transaction", back_populates="merchant")
    


class Customer(Base):
    __tablename__ = "customer"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(VARCHAR(100))
    email = Column(VARCHAR(100))
    credit_limit = Column(Float, nullable=False)

    # FIXED: should be "Transaction", not "Transactions"
    # matches Transaction.customer (below)
    transactions = relationship("Transaction", back_populates="customer")


class Transaction(Base):
    __tablename__ = "transaction"
    id = Column(Integer, primary_key=True, autoincrement=True)
    customer_id = Column(Integer, ForeignKey('customer.id'), nullable=False)
    merchant_id = Column(Integer, ForeignKey('merchant.id'), nullable=False)
    trans_amount = Column(Integer)

    # FIXED: should match Merchant.transactions
    merchant = relationship("Merchant", back_populates="transactions")

    # FIXED: should match Customer.transactions
    customer = relationship("Customer", back_populates="transactions")
    is_repaid = Column(Boolean, default=False, nullable=False)


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False)
    password = Column(String(255), nullable=False)