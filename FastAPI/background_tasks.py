from fastapi import FastAPI, BackgroundTasks
from pydantic import BaseModel
import asyncio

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

app3= FastAPI()

def send_email(email:str):
    print(f"Sending email to {email}")

app3.post("/register")
def register(email: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(send_email, email)
    return{
        "message": "Registration successful"
    }


app4= FastAPI()

def process_order(order_id: int):
    print(f"order {order_id} saved")

@app4.post("/order")
def add_task(order_id: int, background_tasks: BackgroundTasks):
    background_tasks.add_task(process_order, order_id)
    return{
        "message": "order placed successfully"
    }

app5=FastAPI()

def process_order(order_id: int):
    print(f"Processing order {order_id}")

def send_email(order_id: int):
    print(f"Sending email for order {order_id}")

def log_activity(order_id: int):
    print(f"Logging order {order_id}")

@app5.post("/order")
def add_order(order_id: int, background_tasks: BackgroundTasks):
    background_tasks.add_task(process_order, order_id)
    background_tasks.add_task(send_email, order_id)
    background_tasks.add_task(log_activity, order_id)
    return {
        "message": "Order placed successfully"
    }

app6=FastAPI()

def save_user(user_id: int):
    print(f"user {user_id} saved")

def send_email(user_id: int):
    print(f"Welcome user {user_id}")

def log_activity(user_id: int):
    print(f"create user log with id {user_id}")

@app6.post("/register")
def add_user(user_id: int, background_tasks: BackgroundTasks):
    background_tasks.add_task(save_user, user_id)
    background_tasks.add_task(send_email, user_id)
    background_tasks.add_task(log_activity, user_id)
    return {
        "message": "user registered successfully"
    }

app7= FastAPI()

async def process_payment(order_id: int):
    await asyncio.sleep(2)
    print(f" payment of order {order_id} is processing")

@app7.post("/payment")
async def post_payment(order_id: int, background_tasks: BackgroundTasks):
    background_tasks.add_task(process_payment, order_id)
    return {
        "message": "Payment processing started"
    }