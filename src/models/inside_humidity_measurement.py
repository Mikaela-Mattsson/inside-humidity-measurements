from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel


class InsideHumidityMeasurement(BaseModel):
    meausurement_id: UUID
    device_id: str
    type: str
    location: str
    value: Decimal
    unit: str
    timestamp: datetime 