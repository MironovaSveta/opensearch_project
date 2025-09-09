from fastapi import FastAPI
from core.lifespan import lifespan
from routes import documents, metrics

app = FastAPI(lifespan=lifespan)

app.include_router(documents.router)
app.include_router(metrics.router)
