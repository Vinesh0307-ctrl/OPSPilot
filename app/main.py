from fastapi import FastAPI
from app.api.incidents import router as incidents_router

app = FastAPI(
    title="OpsPilot API",
    description="API for OpsPilot, an incident management and investigation system.",
    version="0.1.0"
)

@app.get("/")
async def root():
    return {"message": "Welcome to OpsPilot API!"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

app.include_router(incidents_router, prefix="/api/v1")



