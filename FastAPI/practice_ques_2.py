from fastapi import FastAPI, Path, Query, Request, Response, Header, Cookie, File, UploadFile, Form, HTTPException, Depends
from fastapi.responses import JSONResponse
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from datetime import datetime, timedelta, timezone
from pydantic import BaseModel, Field

#que-1
app = FastAPI()

@app.get("/hello")
def get_hello():
    return {
        "message": "Welcome"
    }

#que-2
app2= FastAPI()

@app2.get("/users/{user_id}")
def get_user(
    name: str= Path(min_length=3),
    user_id: int= Path(gt=0)
    ):
    return{
        "name": name,
        "user_id": user_id
    }

#que-3
app3= FastAPI()

@app3.get("/products")
def get_product(
    category: str,
    min_price: int= Query(gt=99)
):
    return{
        "category": category,
        "min_price": min_price
    }

#que-4,5
app4= FastAPI()

class info(BaseModel):
    name: str
    marks: int = Field(ge=0, le=100)
    age: int = Field(ge=18, le=30)

@app4.post("/students")
def post_student(data: info):
    return data

#que-6
app6= FastAPI()

class emp(BaseModel):
    name: str
    age: int

@app6.get("/employees/{id}", response_model=emp)
def get_employee(id):
    return{
        "name": "rohan",
        "age": 23
    }

#que-7
app7=FastAPI()

@app7.post("/register")
def reg():
    return JSONResponse(
        status_code= 201,
        content= {"message": "user registered"}
    )

#que-8
app8= FastAPI()

@app8.get("/device")
def get_device(user_agent: str= Header()):
    return{
        "user_agent": user_agent
    }

#que-9
app9=FastAPI()

@app9.post("/login")
def post_login(response: Response):
    response.set_cookie(
        key= "session_id",
        value= "abc123"
    )

    return{
        "message": "logged in"
    }

#que-10
app20=FastAPI()

@app20.post("/upload")
def post_image(file: UploadFile = File()):
    return{
        "name": file.filename
    }

#que-11
app11= FastAPI()

products= {
    1: {"name": "Laptop", "price": 50000},
    2: {"name": "Mobile", "price": 20000},
    3: {"name": "Keyboard", "price": 1500}
}

@app11.get("products/{id}")
def get_product(id: int):
    if id not in products:
        raise HTTPException(
            status_code= 404,
            detail= "product not found"
        )

    return products[id]


#que-12
app12=FastAPI()

API_KEY= "mysecret123"

def verify_api_key(x_api_key: str= Header()):
    if x_api_key != API_KEY:
        raise HTTPException(
            status_code=401,
            detail= "Invalid API key"
        )

    return x_api_key

@app12.get("/protected")
def endpoint(api_key: str= Depends(verify_api_key)):
    return{
        "message": "you have accessed"
    }
