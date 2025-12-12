from fastapi import APIRouter
from ..schemas import VersionResponse
from ..config import settings

router = APIRouter(prefix="/metadata", tags=["Metadata"])

@router.get("/version", response_model=VersionResponse)
async def get_version():
    return VersionResponse(version=settings.VERSION)
