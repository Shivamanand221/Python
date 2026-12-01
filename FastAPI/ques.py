from fastapi import FastAPI, Path, Query, status, Header, Cookie, Response, Form
from pydantic import BaseModel, Field

app = FastAPI()

@app.get("/students")
def get_students():
    return {"message": "Get students"}

@app.post("/students")
def create_student():
    return {"message": "student created"}

@app.put("/students")
def update_student():
    return {"message": "student updated"}

@app.patch("/students")
def partial_update_student():
    return {"message": "student partially updated"}

@app.delete("/students")
def delete_student():
    return {"message": "student deleted"}


app1=FastAPI()

@app1.get("/users/{id}/orders/{order_id}")
def get_user(
    id:int= Path(gt=0),
    order_id: int= Path()
):
    return{
        "user": id,
        "order": order_id
    }

app2=FastAPI()

@app2.get("/products")
def get_product(
    category: str = "all",
    price: int = Query(gt=0),
    name: str = Query(min_length=3)
):
    return{
        "category": category,
        "price": price,
        "name": name 
    }

app3=FastAPI()

class emp(BaseModel):
    name: str
    age: int
    department: str
    salary: float

@app3.post("/employee")
def post_employee(employee: emp):
    return{
        "name": employee.name,
        "age": employee.age,
        "department": employee.department,
        "salary": employee.salary
    }

class Pro(BaseModel):
    name: str = Field(min_length=3)
    price: float = Field(gt=0)
    quantity: int = Field(ge=1)
    in_stock: bool = True

product = Pro(
    name= "rahul",
    price=222,
    quantity= 3,
    in_stock= True
)

print(
    product.name,
    product.price,
    product.quantity,
    product.in_stock
)

class Emp(BaseModel):
    name: str = Field(min_length=3, max_length=30)
    age: int = Field(ge=18, le=60)
    salary: float = Field(gt=10000)
    email: str = Field(min_length=5)

employee1= Emp(
    name= "rahul",
    age= 19,
    salary=11000,
    email="rahul@gmail.com"
)

print(
    employee1.name,
    employee1.age,
    employee1.salary,
    employee1.email
)

app4= FastAPI()

class Stu(BaseModel):
    name: str
    age: int
    course: str

@app4.get("/students", response_model=Stu)
def get_student():
    return{
        "name": "Rahul",
        "age": 19,
        "course": "python",
        "password": "mypass1"
    }

app5= FastAPI()

@app5.post("/users", status_code=status.HTTP_201_CREATED)
def create_user():
    return {
        "message": "user created successfully" 
    }

app6=FastAPI()

@app6.post("/register", status_code= status.HTTP_201_CREATED)
def post_register():
    return{
        "message": "Registration Successful"
    }

app7= FastAPI()

@app7.get("/cient-info")
def get_info(
    user_agent: str | None = Header(default=None),
    accept_language: str | None = Header(default=None)
):
    return{
        "user_agent": user_agent,
        "accept_language": accept_language
    }

app8= FastAPI()

@app8.get("/login")
def set_cookie(response: Response):
    response.set_cookie(
        key= "username",
        value= "Rahul",
        max_age= 3600
    )

    return{
        "meassage": "login successful"
    }

@app8.get("/profile")
def get_cookie(
    username: str | None= Cookie(default=None),
):
    return{
        "username": username
    }

@app8.get("/logout")
def delete_cookie(
    response: Response
):
    response.delete_cookie(key="username")
    return{
        "message": "logged out"
    }

app9= FastAPI()

@app9.post("/register")
def register_form(
    username: str = Form(),
    email: str = Form(),
    age: int | None = Form(default=None)
):
    return{
        "username": username,
        "email": email,
        "age": age
    }