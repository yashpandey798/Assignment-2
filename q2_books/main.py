from fastapi import FastAPI
from routers import books

app = FastAPI(title="Q2 - Books of Ice and Fire")

app.include_router(books.router, prefix="/api", tags=["Books"])