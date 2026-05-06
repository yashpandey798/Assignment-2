from fastapi import FastAPI
from routers import characters

app = FastAPI(title="Q3 - Characters of Ice and Fire")

app.include_router(characters.router, prefix="/api", tags=["Characters"])