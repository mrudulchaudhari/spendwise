from typing import Literal

from pydantic import BaseModel

from spendwise.core.config import Environment


class HealthResponse(BaseModel):
    status: Literal["ok"]
    version: str
    environment: Environment
