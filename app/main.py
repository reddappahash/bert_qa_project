from fastapi import FastAPI
from app.api import router

app = FastAPI(
    title="BERT Question Answering API",
    description="Extractive Q&A using BERT",
    version="1.0.0"
)

app.include_router(router, prefix="/api")
