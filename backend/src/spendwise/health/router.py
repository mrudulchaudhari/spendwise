from typing import Annotated

from fastapi import APIRouter, Depends

from spendwise import __version__
from spendwise.core.config import Settings, get_settings
from spendwise.health.schemas import HealthResponse

router = APIRouter(prefix="/health", tags=["health"])


@router.get("", operation_id="get_health")
async def get_health(settings: Annotated[Settings, Depends(get_settings)]) -> HealthResponse:
    return HealthResponse(status="ok", version=__version__, environment=settings.environment)
