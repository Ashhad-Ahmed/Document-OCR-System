import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes.health import router as health_router
from app.api.routes.ocr import router as ocr_router

app = FastAPI(
    title="Document OCR System",
    description="OCR and document intelligence API",
    version="1.0.0",
)

# Comma-separated list of allowed frontend origins, e.g.
# ALLOWED_ORIGINS="https://my-frontend.vercel.app,http://localhost:5173"
allowed_origins = [
    origin.strip()
    for origin in os.getenv("ALLOWED_ORIGINS", "http://localhost:5173").split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router)
app.include_router(ocr_router)


@app.get("/")
def root():
    return {"message": "Document OCR System API is running"}