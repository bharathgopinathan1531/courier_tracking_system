from fastapi import FastAPI
from database import engine, Base
from routers import customer
from routers import package
from routers import shipment
from routers import tracking
from schemas import Login
from auth import create_access_token
import models

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(tracking.router)

app.include_router(shipment.router)

app.include_router(customer.router)

app.include_router(package.router)

@app.get("/")
def home():
    return {"message": "Courier Tracking System Running"}

@app.post("/login")
def login(user: Login):

    if user.username == "admin" and user.password == "admin123":

        token = create_access_token(
            {"sub": user.username}
        )

        return {
            "access_token": token,
            "token_type": "bearer"
        }

    return {"message": "Invalid credentials"}

