from fastapi import FastAPI
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Database connected")

    yield

    print("Database disconnected")

app=FastAPI(lifespan=lifespan)