from fastapi import FastAPI, Request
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

@asynccontextmanager
async def lifespan(app: FastAPI):

    # Startup
    print("Redis connected")
    app.state.redis = "Connected"

    try:
        yield

    finally:
        # Shutdown
        print("Redis disconnected")
        app.state.redis = None


app = FastAPI(lifespan=lifespan)


@app.get("/")
def home():
    return {
        "redis_status": app.state.redis
    }