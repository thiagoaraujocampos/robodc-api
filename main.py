import threading
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .config import settings
from .routers import ros_router, led_router, metadata_router
from .services import ros_service

@asynccontextmanager
async def lifespan(app: FastAPI):
    threading.Thread(
        target=lambda: ros_service.initialize_node(settings.ROS_NODE_NAME),
        daemon=True
    ).start()
    
    yield

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION,
    description="API para fornecer os dados utilizados pelo RoboDC com suporte a ROS1 e ROS2",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(ros_router)
app.include_router(led_router)
app.include_router(metadata_router)

@app.get("/")
async def root():
    return {
        "message": "RoboDC API",
        "version": settings.VERSION,
        "ros_version": settings.ROS_VERSION
    }
