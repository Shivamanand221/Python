from fastapi import FastAPI, Request
from contextlib import asynccontextmanager
from sqlalchemy.ext.asyncio import create_async_engine
import httpx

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


DATABASE_URL = "postgresql+asyncpg://postgres:password@localhost:5432/mydb"

@asynccontextmanager
async def lifespan(app: FastAPI):

    # Startup
    engine = create_async_engine(DATABASE_URL)

    app.state.engine = engine

    print("Database engine created")

    try:
        yield

    finally:
        # Shutdown
        await engine.dispose()
        print("Database engine disposed")

app = FastAPI(lifespan=lifespan)

DATABASE_URL = "postgresql+asyncpg://postgres:password@localhost:5432/mydb"

@asynccontextmanager
async def lifespan(app: FastAPI):

    # Startup
    engine = create_async_engine(DATABASE_URL)

    app.state.engine = engine

    print("Database engine created")

    try:
        yield

    finally:
        # Shutdown
        await engine.dispose()
        print("Database engine disposed")

app = FastAPI(lifespan=lifespan)

@asynccontextmanager
async def lifespan(app: FastAPI):

    # Startup
    async with httpx.AsyncClient() as client:
        app.state.http_client = client

        print("HTTP client initialized")

        yield

    # Shutdown
    print("HTTP client closed")


app = FastAPI(lifespan=lifespan)


@app.get("/users")
async def get_users(request: Request):

    client = request.app.state.http_client

    response = await client.get(
        "https://jsonplaceholder.typicode.com/users"
    )

    return response.json()