from fastapi import FastAPI
import asyncio

app= FastAPI()

@app.get("/hello")
async def hello():
    await asyncio.sleep(3)
    return {"message": "Hello"}

# async def task1():
#     print("task 1 started")
#     await asyncio.sleep(3)
#     print("task 1 finished")

# async def task2():
#     print("Task 2 started")
#     await asyncio.sleep(1)
#     print("Task 2 finished")

# async def main():
#     await asyncio.gather(task1(), task2())

# asyncio.run(main())

# async def task3():
#     print("Task 1 started")
#     await asyncio.sleep(3)
#     print("Task 1 finished")

# async def main():
#     task= asyncio.create_task(task3())
#     print("Main continues")
#     await task

# asyncio.run(main())

# async def hello():
#     return "Hello"

# async def main():
#     result = await hello()
#     print(result)

# asyncio.run(main())

app1= FastAPI()

@app1.get("/wait")
async def get_wait():
    await asyncio.sleep(3)
    return {"message": "Finished"}

async def task1():
    await asyncio.sleep(3)
    return "Task 1 done"

async def task2():
    await asyncio.sleep(2)
    return "Task 2 done"

app2= FastAPI()
@app2.get("/tasks")
async def get_tasks():
    data= await asyncio.gather(task1(), task2())
    return{
            "task1": data[0],
            "task2": data[1]
        }


app3= FastAPI()

@app3.get("/new_tasks")
async def new_tasks():
    task_a = asyncio.create_task(task1())
    task_b = asyncio.create_task(task2())

    result_a = await task_a
    result_b = await task_b

    return{
        "task1": result_a,
        "task2": result_b
    }

app4= FastAPI()

async def get_user():
    await asyncio.sleep(2)
    return "User Data"

async def get_payment():
    await asyncio.sleep(3)
    return "Payment data"

async def get_order():
    await asyncio.sleep(2)
    return "order data"

@app4.get("/dashboard")
async def dashboard():
    user, payment, order= await asyncio.gather(
        get_user(),
        get_payment(),
        get_order()
    )
    return {
        "user": user,
        "payment": payment,
        "order": order
    }

app5= FastAPI()

async def get_products():
    await asyncio.sleep(2)
    return "Product data"

async def get_user():
    await asyncio.sleep(3)
    return "User Data"

async def get_order():
    await asyncio.sleep(1)
    return "order data"

@app5.get("/dashboard")
async def dashboard():
    products, user, order= await asyncio.gather(
        get_products(),
        get_user(),
        get_order()
    )
    return {
        "products": products,
        "user": user,
        "order": order
    }

app6= FastAPI()

async def get_user():
    await asyncio.sleep(3)
    return "User data"

async def get_orders():
    await asyncio.sleep(2)
    return "Order data"

@app6.get("/dashboard")
async def dashboard():
    task= asyncio.create_task(get_user())
    
    order= await get_orders()
    user= await task
    

    return {
        "user": user,
        "order": order
    }