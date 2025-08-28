from fastapi import FastAPI
from app.routers import chemicals, logs

app = FastAPI()

app.include_router(chemicals.router)
app.include_router(logs.router)
