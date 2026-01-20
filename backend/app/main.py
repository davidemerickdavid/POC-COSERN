from fastapi import FastAPI
from routes import upload, dashboard, mapas

app = FastAPI(title="DBF Dashboard")

app.include_router(upload.router, prefix="/api")
app.include_router(dashboard.router, prefix="/api")
app.include_router(mapas.router, prefix="/api")
