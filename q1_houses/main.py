from fastapi import FastAPI
from routers import houses

app = FastAPI(title="Q1 - Houses of Ice and Fire")

app.include_router(houses.router, prefix="/api", tags=["Houses"])