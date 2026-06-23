from fastapi import FastAPI
from routers import dispensaciones


app = FastAPI(title="Pharma API")

app.include_router(dispensaciones.router)