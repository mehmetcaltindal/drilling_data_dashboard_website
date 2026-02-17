from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers.dashboard import router as dashboard_router

app = FastAPI(
    title="Drilling Data Dashboard API",
    description="REST API for drilling data visualization and analytics",
    version="1.0.0",
)

# Allow calling the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(dashboard_router)
