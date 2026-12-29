from fastapi import FastAPI

from .routers import include_router

app = FastAPI()

include_router(app=app)
