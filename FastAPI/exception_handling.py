from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from pydantic import BaseModel

app= FastAPI()

@app.get("/students/{student_id}")
def get_student(student_id: int):

    if student_id != 101:
        raise HTTPException(
            status_code= 404,
            detail= "Student not found"
        )

    return {
        "id": 101,
        "name": "rohan"
    }


app1= FastAPI()

@app1.get("/products/{product_id}")
def get_product(product_id: int):

    if product_id != 101:
        raise HTTPException(
            status_code= 404,
            detail= "Product not found"
        )

    return {
        "id": 101,
        "name": "laptop"
    }


app2= FastAPI()

@app2.get("/students/{student_id}")
def get_students(student_id: int):

    students= {
        101: "Rohan",
        102: "Aman",
        103: "Rahul"
    }

    if student_id not in students:
        raise HTTPException(
            status_code= 404,
            detail= "Student not found"
        )

    return {
        "id": student_id,
        "name": students[student_id]
    }


app3= FastAPI()

@app3.get("/products/{product_id}")
def get_products(product_id: int):

    products = {
        101: {"name": "Laptop", "price": 50000},
        102: {"name": "Phone", "price": 30000},
        103: {"name": "Tablet", "price": 20000}
    }

    if product_id not in products:
        raise HTTPException(
            status_code= 404,
            detail= "Product not found"
        )
    
    if products[product_id]["price"]>30000:
        raise HTTPException(
            status_code= 400,
            detail= "Product is too expensive"
        )

    return {
        "id": product_id,
        "name": products[product_id]["name"],
        "price": products[product_id]["price"]
    }


app4=FastAPI()

class ProductNotFound(Exception):
    pass

@app4.exception_handler(ProductNotFound)
async def product_not_found_handler(request: Request, exc: ProductNotFound):
    return JSONResponse(
        status_code=404,
        content={
            "detail": "Product not found"
        }
    )

@app4.get("/products/{product_id}")
def get_product(product_id: int):

    products = {
            101: {"name": "Laptop", "price": 50000},
            102: {"name": "Phone", "price": 30000},
            103: {"name": "Tablet", "price": 20000}
        }

    if product_id not in products:
        raise ProductNotFound()


app5= FastAPI()

class InsufficientBalance(Exception):
    pass

@app5.exception_handler(InsufficientBalance)
async def InsufficientBalance_handler(request: Request, exc: InsufficientBalance):
    return JSONResponse(
        status_code=400,
        content={
            "detail": "Insufficient Balance"
        }
    )

@app5.get("/accounts/{account_id}/{withdrawal_amount}")
def withdrawal(account_id: int, withdrawal_amount: int):

    balances= {
        1:10000,
        2:23000,
        3:15000
    }

    if account_id not in balances:
        raise HTTPException(
            status_code=404,
            detail="Account not found"
        )

    if withdrawal_amount<=0:
        raise HTTPException(
            status_code=404,
            detail="Invalid amount"
        )

    if balances[account_id]< withdrawal_amount:
        raise InsufficientBalance()

    balances[account_id]-=withdrawal_amount

    return{
        "message": "Withdrawal successful",
        "remaining_balance": balances[account_id]
    }

app6= FastAPI()

app6.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )

@app6.get("/test")
def test():
    result= 10/0
    return {"result": result}

app7= FastAPI()

@app7.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code= 500,
        content={
            "success": False,
            "message": "Internal Server Error",
            "code": 500
        }
    )

@app7.get("/products/{product_id}")
def get_products(product_id: int):
    if product_id==1:
        return {"product_id": product_id}

    raise HTTPException(
        status_code=404,
        detail= "Product not found"
    )


app8= FastAPI()

class User(BaseModel):
    name: str
    age:int

@app8.exception_handler(RequestValidationError)
async def validation_exception_handler(request:Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={
            "success": False,
            "message": "Validation failed",
            "errors": exc.errors()
        }
    )

@app8.post("/users")
def post_user(user: User):
    return user