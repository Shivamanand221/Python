from fastapi import FastAPI, Path, Query, status, Header, Cookie, Response, Form, File, UploadFile, Depends, HTTPException, Request
from pydantic import BaseModel, Field
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials, HTTPBasic, HTTPBasicCredentials, OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import jwt, JWTError
from datetime import datetime, timezone, timedelta
import time
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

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

app10=FastAPI()

@app10.post("/upload")
async def upload_file(file: UploadFile= File()):
    content= await file.read()

    return {
        "filename": file.filename,
        "size": len(content)
    }

app11=FastAPI()

@app11.post("/uploads")
async def upload_files(
    files: list[UploadFile]= File()
):
    result=[]
    for file in files:
        content= await file.read()
        result.append({
            "filename": file.filename,
            "content_type": file.content_type,
            "file size": len(content)
        })

    return {
        "files": result
    }

app12= FastAPI()

def get_current_user():
    return "rahul"

@app12.get("/profile")
def profile(user: str= Depends(get_current_user)):
    return {
        "user": user
    }

@app12.get("/dashboard")
def dashboard(dashboard_user: str= Depends(get_current_user)):
    return {
        "dashboard_user": dashboard_user
    }

app13=FastAPI()

def get_current_user():
    return "rahul"

@app13.get("/profile")
def get_profile(user: str= Depends(get_current_user)):
    return{
        "user": user
    }

app14=FastAPI()

def get_user():
    return "rahul"

def get_role():
    return "admin"

@app14.get("/info")
def info(user: str= Depends(get_user), role: str = Depends(get_role)):
    return{
        "user": user,
        "role": role
    }

app15=FastAPI()

def create_connection():
    print("Database connected")
    return "DB_CONNECTION"

def get_db():
    db= create_connection()
    try:
        yield db
    finally:
        print("Database connection closed")

@app15.get("/users")
def get_users(db= Depends(get_db)):
    return{"message": "User fetched"}


app16= FastAPI()

def create_connection():
    print("DB Connected")
    return "DB_CONNECTION"

def get_db():
    db= create_connection()
    try:
        yield db
    finally:
        print("connection closed")

@app16.get("/db")
def get_users(db= Depends(get_db)):
    return{
        "message": "User fetched"
    }

app17= FastAPI()

def verify_api_key(api_key: str= Header()):
    if api_key != "12345":
        raise HTTPException(
            status= 401,
            detail= "Invalid api key"
        )
    return "rahul"

@app17.get("/users")
def auth(user: str= Depends(verify_api_key)):
    return{
        "user": user
    }

app18= FastAPI()

security= HTTPBasic()

@app18.get("/profile")
def get_profile(
    credentials: HTTPBasicCredentials= Depends(security)
):
    if credentials.username !="rahul":
        raise HTTPException(
            status_code=401,
            detail="Invalid username"
        )
    if credentials.password !="12345":
        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )
    
    return {
        "message": "Authentication successful",
        "username": credentials.username,
        "password": credentials.password
    }

app19=FastAPI()

security= HTTPBearer()

def verify(credentials: HTTPAuthorizationCredentials= Depends(security)):
              
    token= credentials.credentials
    if token != "abc123":
        raise HTTPException(
            status_code=401,
            detail= "Invalid Token"
        )

    return "rahul"

@app19.get("/dashboard")
def dashboard(user: str= Depends(verify)):
    return{
        "message": "Auth successful",
        "user": user
    }

app20= FastAPI()

oauth2_scheme= OAuth2PasswordBearer(tokenUrl="token")

def verify_token(token: str= Depends(oauth2_scheme)):
    if token!= "abc123":
        raise HTTPException(
            status_code=401,
            detail="Invalid Token"
        )
    return "token verified"

@app20.get("/profile")
def get_profile(result: str= Depends(verify_token)):
    return{
        "message": result
    }

app21= FastAPI()

oauth2_scheme= OAuth2PasswordBearer(tokenUrl="token")

@app21.post("/token")
def post_profile(form_data: OAuth2PasswordRequestForm= Depends()):

    if form_data.username != "rahul" or form_data.password != "12345":
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    return {
        "access_token": "abc123",
        "token_type": "bearer"
    }

@app21.get("/profile")
def get_profile(token: str = Depends(oauth2_scheme)):

    if token != "abc123":
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )

    return {"message": "Login successful"}


app22= FastAPI()

oauth2_scheme= OAuth2PasswordBearer(tokenUrl="token")

@app22.post("/token")
def post_profile(form_data: OAuth2PasswordRequestForm= Depends()):

    global token1

    if form_data.username != "rahul" or form_data.password != "12345":
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    token1= "abc123"
    return {
        "access_token": "abc123",
        "token_type": "bearer"
    }

@app22.get("/profile")
def get_profile(token: str= Depends(oauth2_scheme)):
    if token != token1:
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )

    return {"message": "Login successful"}

SECRET_KEY= "mysecretkey"
ALGORITHM= "HS256"

payload= {
    "sub": "rahul",
    "role": "admin"
}

token= jwt.encode(
    payload,
    SECRET_KEY,
    algorithm= ALGORITHM
)
try:
    decoded = jwt.decode(
        token,
        SECRET_KEY,
        algorithms=[ALGORITHM]
    )
except JWTError:
    raise HTTPException(
        status_code=401,
        detail="Invalid code"
    )

print(decoded)


app23=FastAPI()

SECRET_KEY= "mysecretkey"
ALGORITHM= "HS256"

oauth2_scheme= OAuth2PasswordBearer(tokenUrl="token")

@app23.post("/token")
def post_token(form_data: OAuth2PasswordRequestForm= Depends()):
    if form_data.username != "rahul" or form_data.password != "12345":
        raise HTTPException(
            status_code= 401,
            detail= "Invalid credentials"
        )

    payload= {
        "sub": "rahul",
        "role": "admin",
        "exp": datetime.now(timezone.utc)+ timedelta(minutes=30)
    }

    access_token= jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

def verify_token(token: str= Depends(oauth2_scheme)):
    try:
        decoded= jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )
        return decoded
    
    except JWTError:
        raise HTTPException(
            status_code= 401,
            detail= "Invalid token"
        )

@app23.get("/profile")
def get_profile(user: dict= Depends(verify_token)):
    return{
        "username": user["sub"],
        "role": user["role"]
    }

@app23.get("/dashboard")
def get_dashboard(user: dict= Depends(verify_token)):
    return{
        "message": f"Welcome {user['sub']}",
        "role": user['role']
    }

@app23.get("/admin")
def get_admin(user: dict= Depends(verify_token)):
    if user["role"] != "admin":
        raise HTTPException(
            status_code= 403,
            detail= "Forbidden"
        )
    return {
        "meassage": "Welcome admin"
    }

app24= FastAPI()

@app24.middleware("http")
async def middle_ware(request: Request, call_next):
    
    start_time= time.time()

    print(request.url, request.method)

    response= await call_next(request)

    progress_time= time.time()-start_time

    print(response.status_code)

    response.headers["X-Progress-Time"]= str(progress_time)

    return response

@app24.middleware("http")
async def middleware1(request: Request, call_next):

    print("Middleware1-Before")
    response= await call_next(request)
    print("Middleware1-After")

    return response

@app24.middleware("http")
async def middleware2(request: Request, call_next):

    print("Middleware2-Before")
    response= await call_next(request)
    print("Middleware2-After")

    return response

app24.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials= True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"]
)

@app24.get("/users")
def get_users():
    return{
        "users": ["Rahul", "Aman"]
    }

class post_name(BaseModel):
    name: str= "Shivam"

@app24.post("/users")
def post_users(name: post_name):
    return{
        "message": "User Created",
        "name": name.name
    }


app25= FastAPI()

products= {
    1: "Laptop",
    2: "Mobile"
}

@app25.get("/products/{product_id}")
def get_product(product_id: int):

    if product_id not in products:
        raise HTTPException(
            status_code= 404,
            detail= "product not found"
        )
    return {
        "product": products[product_id]
    }

