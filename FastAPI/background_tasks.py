from fastapi import FastAPI, BackgroundTasks
from pydantic import BaseModel

app=FastAPI()

def send_email():
    print("email sent")

@app.post("/register")
def register(background_tasks: BackgroundTasks):
    background_tasks.add_task(send_email)

    return{"message":"registration successfull"}

app1= FastAPI()

class User(BaseModel):
    username: str

def save_user(username: str):
    print(f"user {username} saved")

@app1.post("/register")

def post_user(data: User, background_tasks: BackgroundTasks):

    background_tasks.add_task(save_user, data.username)

    return{"message": "Registration successful"}


app2= FastAPI()

class User(BaseModel):
    product: str
    quantity: int

def save_order(product: str, quantity: int):
    print(f"Order Saved: {product} x {quantity}")

@app2.post("/order")
def post_order(data: User, background_tasks: BackgroundTasks):
    background_tasks.add_task(save_order, data.product, data.quantity)

    return {"message": "Order placed successfully"}