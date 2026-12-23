from typing import Optional
from pydantic import BaseModel,Field
from datetime import datetime,timezone
from enum import Enum

class SeverityEnum(str, Enum):
    LOW="low"
    MEDIUM="medium"
    HIGH="high"
    CRITICAL="critical"

class StatusEnum(str, Enum):
    OPEN="open"
    INVESTIGATING="investigating"
    RESOLVED="resolved"
  

class IncidentCreate(BaseModel):
    title: str= Field(min_length=5, max_length=150)
    description: str=Field(min_length=10, max_length=500)
    severity: SeverityEnum
    service_name: str=Field(min_length=1)

class IncidentResponse(BaseModel):
    title:str
    description:str
    severity:SeverityEnum
    service_name:str
    status: StatusEnum = StatusEnum.OPEN
    incident_id:str
    created_at:datetime=Field(
        default_factory=lambda: datetime.now(timezone.utc)
        )




