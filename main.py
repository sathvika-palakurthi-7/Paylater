from fastapi import FastAPI
from paylaterdatabase.database import SessionLocal,engine
from models import Base

from routes.customer import router as customer_router

from routes.merchant import router as merchant_router
from routes.transaction import router as transaction_router
from routes.auth import router as auth_router

Base.metadata.create_all(bind = engine)
app = FastAPI()

app.include_router(customer_router)


app.include_router(merchant_router)
app.include_router(transaction_router)
app.include_router(auth_router)
