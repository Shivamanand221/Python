from fastapi import FastAPI
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Database connected")

    yield

    print("Database disconnected")

app1=FastAPI(lifespan=lifespan)

@asynccontextmanager
async def lifespan(app1: FastAPI):

    app1.state.message = "Application is running"

    print("Application started")

    yield

    print("Application shutting down")

app1 = FastAPI(lifespan=lifespan)

@app1.get("/")
def home(request: Request):
    return {
        "message": request.app.state.message
    }