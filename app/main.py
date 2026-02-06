import sys; print(sys.executable)

from contextlib import asynccontextmanager

from fastapi import FastAPI

# from server.app.handles import  router as handles_router
# from server.app.db.connect import init_db

from .handles import  router as handles_router
from .db.connect import init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    # print("App start")
    await init_db()
    yield
    # print("App shutdown")

app = FastAPI(lifespan=lifespan)

app.include_router(handles_router)