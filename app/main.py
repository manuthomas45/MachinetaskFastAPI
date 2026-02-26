from fastapi import FastAPI
from .database import engine
from . import models
from .routers import user

app = FastAPI()
# print(engine)
models.Base.metadata.create_all(bind=engine)

app.include_router(
    user.router,
    prefix="/users",
    tags=["Users"]
)